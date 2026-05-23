---
agent: "agent"
description: Update the memory bank — review all files, refresh active.md, progress.md, tasks/_index.md.
---

Update the `memory-bank/` to reflect current reality.

Steps:
1. Read every file in `memory-bank/` (skip `tasks/TASK*` unless the user mentions a task).
2. Refresh `active.md` (current focus, recent changes, next steps).
3. Refresh `progress.md` (what works, what's in progress, what's blocked, known issues).
4. Refresh `tasks/_index.md` if any task statuses changed.
5. If the user asks to learn from recent work, mentions chronicles/sessions, or recent context is unclear, run the `/copilot-chronicles` logic first: inspect current debug log, `workspaceStorage/*/chatSessions/*.jsonl`, `*/GitHub.copilot-chat/transcripts/`, and session-store tools when available. Extract only verified durable lessons; never paste raw transcripts or secrets.
6. Refresh `instructions.md` with durable workflow learnings from recent sessions: repeated short prompts, command/deploy proof requirements, repo-boundary rules, and gotchas that cost time.
7. Keep memory concise: consolidate duplicated facts into their single home instead of copying long prose across pages.
8. Verify `index.md` lists every page with an accurate one-line summary.
9. Append to `log.md`: `## [YYYY-MM-DD] update | memory-bank refresh` with bullets describing what changed.
10. Report a short summary of edits, changed files, chronicle sources inspected if any, and any stale facts intentionally left alone.
