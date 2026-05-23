---
agent: "agent"
description: Run a brain lint — find contradictions, stale info, gaps; verify index.md.
---

Lint the `memory-bank/` brain.

Steps:
1. Read `memory-bank/index.md`, `active.md`, `instructions.md`, `progress.md`.
2. If the lint was triggered by recent confusing sessions or user corrections, inspect Copilot chronicles with the `/copilot-chronicles` safety rules and compare extracted lessons against the brain.
3. Spot-check the wiki pages listed in `index.md` for contradictions with each other and with the current code.
4. Identify:
   - Concepts mentioned but not documented (gaps).
   - Pages whose content is superseded by recent code (stale).
   - Duplicated facts (should be consolidated to one home).
   - Missing or outdated entries in `index.md`.
5. Report findings in a concise table: **page · issue · suggested fix**.
6. Fix what is safe and obvious; leave ambiguous fixes for the user to confirm.
7. Append an entry to `log.md`: `## [YYYY-MM-DD] lint | <summary>`.
