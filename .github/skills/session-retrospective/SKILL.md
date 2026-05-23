---
name: session-retrospective
description: "Run a short retrospective after a complex Copilot session: inspect current work, terminal outcomes, chronicles, changed files, and update memory-bank, prompts, instructions, agents, or skills with durable lessons."
argument-hint: "optional focus"
---

# Session Retrospective

Use after complex debugging, deployment, workflow tuning, or repeated user corrections.

Workflow:
1. Inspect changed files in relevant nested repos, never parent workspace root as project truth.
2. Review recent terminal outcomes and current Copilot debug/session log when available.
3. Identify what cost time, what worked, what user corrected, and what should become a rule.
4. Persist durable lessons only:
   - `memory-bank/instructions.md` for workflow/gotcha/preference.
   - `memory-bank/active.md` or `progress.md` for status changes.
   - `.github/prompts/*.prompt.md` for repeatable manual workflows.
   - `.github/skills/*/SKILL.md` for auto-discovered domain playbooks.
   - `.github/copilot-instructions.md` only for compact always-on behavior.
5. Append `memory-bank/log.md`: `## [YYYY-MM-DD] retro | <focus>`.

Do not print raw transcripts, secrets, state contents, tfvars values, or private data. Do not commit unless explicitly asked.
