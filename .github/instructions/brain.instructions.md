---
applyTo: 'memory-bank/**'
description: Brain (memory-bank) protocol — operations, file roles, task management, consistency rules.
---

# Brain Protocol

The brain lives in `memory-bank/` and is the project's single source of truth across sessions. The user directs; you do the bookkeeping.

## Layout

```
memory-bank/
  index.md          # Master catalog — every page listed with one-line summary
  log.md            # Append-only chronological record of activity
  project.md        # What this project is, why it exists, scope, goals
  architecture.md   # System design, patterns, tech stack, key decisions
  active.md         # Current focus, recent changes, next steps
  progress.md       # What works, what's left, known issues
  instructions.md   # Learned patterns, preferences, gotchas (learning journal)
  tasks/
    _index.md       # All tasks listed by status
    TASK###-name.md  # Individual task files with full context
  # Domain & Feature wiki pages:
  streaming.md, auth.md, langgraph-agent.md, shopping-profiles.md,
  observability.md, infrastructure.md, database.md
```

## Core Principles

1. **Knowledge compounds.** Don't re-derive — build on what exists.
2. **The LLM maintains everything.** Cross-references, consistency, filing.
3. **`index.md` is your map.** Check it before searching the codebase.
4. **`log.md` is your timeline.** Format: `## [YYYY-MM-DD] verb | subject`.

## Session Start (read in order)

1. `index.md` — what exists
2. `active.md` — what's currently happening
3. `instructions.md` — learned patterns
4. `progress.md` — current status

Only read other pages as needed.

## Operations

- **Work (default):** execute task → update affected pages → append to `log.md` → sync `index.md` if pages added/changed.
- **Ingest:** new knowledge arrives → decide update vs new page → update cross-refs → update `index.md` → append to `log.md`.
- **Lint** (on "lint brain"): find contradictions, stale info, gaps; verify `index.md`; fix what you can.
- **Update** (on "update memory bank" / "update brain"): review ALL files; focus on `active.md`, `progress.md`, `tasks/_index.md`.

## File Roles

| File | Purpose |
|------|---------|
| `project.md` | Foundation. Updated rarely. |
| `architecture.md` | System design + rationale. Update when architecture evolves. |
| `active.md` | "Where was I?" — updated frequently. |
| `progress.md` | Status tracker. Update after completing work. |
| `instructions.md` | Learning journal: build cmds, conventions, gotchas, preferences. |
| `index.md` | Catalog of every page. Always sync. |
| `log.md` | Append-only timeline. |

## Task Management

On **add task** / **create task**:
1. Create `tasks/TASK###-name.md`
2. Update `tasks/_index.md`

Task file template:

```markdown
# TASK### - Name

**Status:** Pending | In Progress | Completed | Abandoned
**Created:** YYYY-MM-DD
**Updated:** YYYY-MM-DD

## Request
[What the user asked for]

## Plan
- Step 1

## Subtasks
| ID | Description | Status | Notes |
|----|-------------|--------|-------|
| 1 | ... | Not Started | |

## Log
### YYYY-MM-DD
- What happened, decisions made, issues encountered
```

Commands:
- **show tasks [filter]** — display (all/active/pending/completed/blocked)
- **update task [ID]** — add progress, update status

## Auto-Persist Rules

Persist a fact the moment any of these are true:
- It changes how the system runs (build/run, port, env var, migration, infra step).
- It changes a public contract (API endpoint, SSE event, OpenAPI spec, DB schema, message format).
- It encodes a decision or tradeoff — capture the *why*.
- It's a non-obvious gotcha that cost time.
- It's a user preference (tone, style, workflow, tooling).
- It introduces or removes a cross-service pattern (auth, tracing, logging, request IDs).

Skip facts obvious from code or already documented.

### Where to write

| Type of fact | Destination |
|--------------|-------------|
| Current focus / "where was I" | `active.md` |
| Feature status, what works, known issues | `progress.md` |
| Build/run commands, conventions, gotchas | `instructions.md` |
| Architectural decisions and rationale | `architecture.md` |
| Domain mechanics (auth/streaming/agent/db/etc.) | matching wiki page |
| User preferences spanning all sessions | `instructions.md` (User Preferences) |
| Anything new and distinct | new wiki page + register in `index.md` |
| Every persistence | one-line entry in `log.md` |

## Consistency Rules

- After updating any page, sync `index.md` if titles/summaries changed and append to `log.md`.
- Cross-references are bidirectional.
- One fact, one home — consolidate duplication.
- Prefer updating an existing page over creating a new one.
- Keep entries terse — write for an LLM reloading context.
- On contradictions: newer code wins → fix the brain → log the correction.

## Lint Cadence

Run a brain lint when:
- User says "lint brain" / "update brain" / "update memory bank".
- After a major refactor or multi-file feature lands.
- When you notice two pages disagree.

## Style

Brain files stay in normal English prose even when chat is in caveman mode.
