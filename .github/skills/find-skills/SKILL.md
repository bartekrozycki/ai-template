---
name: find-skills
description: "Find, evaluate, install, or create agent skills for specialized workflows. Use when the user asks how to add capabilities, find a skill, install a skill, or improve Copilot with external or repo-local skills."
argument-hint: "capability/domain"
---

# Find Skills

Help decide between external skills, repo-local skills, prompts, and agents.

Rules:
- Prefer `.github/skills/<name>/SKILL.md` for Nokoma-specific auto-discovered playbooks.
- Prefer `.github/prompts/*.prompt.md` for explicit slash workflows.
- Prefer `.github/agents/*.agent.md` for focused personas/context isolation.
- Use user-level `~/.agents/skills` only for cross-workspace capabilities or bundled scripts/assets.
- Verify quality before recommending external skills: source reputation, install count, repo health/stars, overlap with existing repo customizations.
- Install only after user approval unless explicitly asked.

When no good external skill exists, create a repo-local skill/prompt pair for this workspace.
