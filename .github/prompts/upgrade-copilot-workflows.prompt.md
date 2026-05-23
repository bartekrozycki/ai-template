---
agent: "agent"
description: "Review and upgrade this repo's Copilot customizations: instructions, prompts, agents, workflow routing, and repo-local skill wrappers. Use when the user asks to improve Copilot workflows or make the agent work more efficiently."
argument-hint: "optional focus, e.g. gitops, web UI, memory-bank, skills"
---

Upgrade the Nokoma Copilot workflow layer for the user's focus.

Required context:
1. Read `memory-bank/index.md`, `active.md`, `instructions.md`, and `progress.md`.
2. Read `.github/copilot-instructions.md`, `.github/README.md`, relevant `.github/instructions/*.instructions.md`, `.github/prompts/*.prompt.md`, and `.github/agents/*.agent.md` for the target area.
3. If the request mentions skills, check both `.github/prompts` and `~/.agents/skills`, then prefer repo-local prompt wrappers for Nokoma-specific workflows.
4. If the request asks to improve future behavior, includes repeated agent mistakes, or references recent sessions, mine Copilot chronicles using `/copilot-chronicles` logic before editing. Use session history as evidence for workflow patterns, then verify against code/brain before persisting.

Decision rules:
- Always-on project behavior -> `.github/copilot-instructions.md` or scoped `.github/instructions/*.instructions.md`.
- Repeatable single workflow -> `.github/prompts/*.prompt.md`.
- Focused persona/context isolation -> `.github/agents/*.agent.md`.
- Durable project fact -> `memory-bank/instructions.md` or matching wiki page.
- Bundled scripts/assets that must work outside this repo -> user-level skill.

Implementation workflow:
1. Normalize the improvement into a short edit map: files to add/update, why, validation.
2. Keep always-loaded instructions compact. Move long procedural details into prompts or scoped instructions.
3. Use clear `description` fields with trigger phrases; this is the discovery surface.
4. Avoid broad `applyTo: '**'` unless the instruction truly must always load.
5. Update `.github/README.md` whenever customizations are added/renamed.
6. Update `memory-bank/instructions.md` and append `memory-bank/log.md` when the workflow changes future sessions.
7. When chronicles drove a change, note the source class inspected (debug log, chatSessions, transcripts, session-store), but never quote raw transcripts or secret-bearing content.
8. Validate YAML frontmatter and report changed files.

Final response must include what changed, which workflow it improves, validation run, and any remaining manual step.
