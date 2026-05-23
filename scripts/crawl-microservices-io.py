#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = ["requests", "beautifulsoup4", "html2text"]
# ///
"""
Crawl all microservices.io pattern pages and save as Markdown files.
Usage: uv run scripts/crawl-microservices-io.py
"""

import re
import time
from pathlib import Path
from urllib.parse import urljoin, urlparse

import html2text
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://microservices.io"
INDEX_URL = "https://microservices.io/patterns/index.html"
OUT_DIR = Path(__file__).parent.parent / "docs" / "microservices-io" / "patterns"

HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; nokoma-docs-crawler/1.0)"}

h2t = html2text.HTML2Text()
h2t.ignore_links = False
h2t.ignore_images = True
h2t.body_width = 0
h2t.protect_links = True


def fetch(url: str) -> BeautifulSoup | None:
    try:
        r = requests.get(url, headers=HEADERS, timeout=15)
        r.raise_for_status()
        return BeautifulSoup(r.text, "html.parser")
    except Exception as e:
        print(f"  ERROR fetching {url}: {e}")
        return None


def extract_pattern_urls(index_soup: BeautifulSoup) -> list[tuple[str, str]]:
    """Return list of (url, link_text) for all pattern links in the index."""
    urls = []
    seen = set()
    for a in index_soup.select("a[href]"):
        raw = a["href"]
        # Always resolve to absolute URL first
        href = urljoin(BASE_URL + "/patterns/index.html", raw)
        if not href.startswith("https://microservices.io/patterns/"):
            continue
        # skip index itself and tag/cn pages
        if href.endswith("/index.html") or href.endswith("/index"):
            continue
        if "/cn/" in href or "/tags/" in href:
            continue
        if href not in seen:
            seen.add(href)
            urls.append((href, a.get_text(strip=True)))
    return urls


def extract_main_content(soup: BeautifulSoup, url: str) -> str:
    """Extract only the pattern article content from div.page-content."""
    content = soup.select_one("div.page-content")
    if not content:
        # Fallback: best-effort from main column
        content = (
            soup.select_one("div.col-md-8.col-md-push-3")
            or soup.select_one("article")
            or soup.select_one("main")
            or soup.select_one("body")
        )

    # Strip noise inside the content block
    for sel in ["script", "style", "#disqus_thread", ".disqus",
                ".newsletter", ".widget", "nav", ".post-nav"]:
        for tag in content.select(sel):
            tag.decompose()

    # Fix relative links → absolute
    for a in content.find_all("a", href=True):
        a["href"] = urljoin(BASE_URL, a["href"])

    md = h2t.handle(str(content))

    # Strip tag badge lines — html2text renders them as "[ __tag](<url>)"
    lines = md.splitlines()
    clean = [l for l in lines if not re.match(r"^\s*(\[\s*__[^\]]+\]\(<[^>]+>\)\s*)+\s*$", l)]
    md = "\n".join(clean)

    # Strip promo/bootcamp block ("Want to learn more about this pattern?")
    md = re.sub(
        r"\n## Want to learn more.*?(?=\n## |\Z)",
        "",
        md,
        flags=re.DOTALL | re.IGNORECASE,
    )

    # Collapse 3+ blank lines to 2
    md = re.sub(r"\n{3,}", "\n\n", md)

    # Strip leading hr left over from removed tag badges
    md = re.sub(r"^(# [^\n]+\n\n)?(\* \* \*\n\n)+", r"\1", md)

    return md.strip()


def url_to_filepath(url: str) -> Path:
    """Convert pattern URL to a local file path."""
    path = urlparse(url).path  # e.g. /patterns/data/saga.html
    # strip leading /patterns/ and .html
    rel = re.sub(r"^/patterns/", "", path)
    rel = re.sub(r"\.html$", "", rel)
    return OUT_DIR / f"{rel}.md"


def url_to_category(url: str) -> str:
    """Derive a human-readable category from the URL path."""
    path = urlparse(url).path  # e.g. /patterns/data/saga.html
    parts = path.strip("/").split("/")  # ['patterns', 'data', 'saga.html']
    if len(parts) >= 3:
        return parts[1].replace("-", " ").title()
    return "General"


def clean_markdown(md: str, title: str, url: str) -> str:
    md = md.strip()
    # Strip duplicate h1 at the top of content (already in frontmatter title)
    md = re.sub(r"^# [^\n]+\n\n", "", md)
    category = url_to_category(url)
    frontmatter = (
        "---\n"
        f'title: "{title}"\n'
        f'source: "{url}"\n'
        f'category: "{category}"\n'
        f'site: "microservices.io"\n'
        "---\n\n"
        f"# {title}\n\n"
    )
    return frontmatter + md


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    print(f"Fetching index: {INDEX_URL}")
    index_soup = fetch(INDEX_URL)
    if not index_soup:
        raise SystemExit("Failed to fetch index page")

    pattern_urls = extract_pattern_urls(index_soup)
    print(f"Found {len(pattern_urls)} pattern URLs\n")

    for i, (url, link_text) in enumerate(pattern_urls, 1):
        out_path = url_to_filepath(url)
        if out_path.exists():
            print(f"[{i}/{len(pattern_urls)}] SKIP (exists): {out_path.name}")
            continue

        print(f"[{i}/{len(pattern_urls)}] {url}")
        soup = fetch(url)
        if not soup:
            continue

        # Page title
        title_tag = soup.select_one("h1") or soup.select_one("title")
        title = title_tag.get_text(strip=True) if title_tag else link_text or url

        md = extract_main_content(soup, url)
        md = clean_markdown(md, title, url)

        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(md, encoding="utf-8")
        print(f"           -> {out_path.relative_to(out_path.parents[4])}")

        time.sleep(0.3)  # be polite

    print("\nDone.")


if __name__ == "__main__":
    main()
