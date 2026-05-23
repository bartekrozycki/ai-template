---
agent: "agent"
description: "Run a short retrospective after a complex Copilot session: inspect current work, terminal outcomes, chronicles, changed files, and update memory-bank or prompts with durable lessons."
argument-hint: "optional focus, e.g. after deploy, after debugging, after UI iteration"
---

Run a concise session retrospective and persist useful learning.

Workflow:
1. Inspect changed files in the relevant nested repos, never the parent workspace root as project truth.
2. Review recent terminal outcomes and the current Copilot session/debug log when available.
3. Identify what cost time, what worked, what the user corrected, and what should become a workflow rule.
4. Persist only durable lessons:
   - `memory-bank/instructions.md` for workflow/gotcha/preference
   - `memory-bank/active.md` or `progress.md` for status changes
   - `.github/prompts/*.prompt.md` for repeatable procedures
   - `.github/copilot-instructions.md` only for compact always-on behavior
5. Append `memory-bank/log.md`: `## [YYYY-MM-DD] retro | <focus>`.
6. Report changed files, lessons saved, and anything skipped as too situational.

Guardrails:
- Do not print raw transcripts, secrets, state contents, tfvars values, or private data.
- Do not commit unless the user explicitly asks.
- Keep the retro short; this is cleanup, not a new research project.
