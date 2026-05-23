---
agent: "agent"
description: "Find, evaluate, and optionally install agent skills for specialized workflows. Use when the user asks how to add capabilities, find a skill, install a skill, or improve Copilot with external skills."
argument-hint: "capability/domain to search for"
---

Help the user find an agent skill or decide whether to create a repo-local prompt instead.

Workflow:
1. Clarify the capability/domain only if the request is ambiguous.
2. Prefer repo-local `.github/prompts/*.prompt.md` for Nokoma-specific workflows that should travel with this repository.
3. Use global skills only for reusable cross-workspace capabilities or bundled assets/scripts that cannot live well as a prompt.
4. Search available skill sources or the Skills CLI when needed.
5. Verify quality before recommending: source reputation, install count, repo health/stars, and whether the skill overlaps with existing `.github/prompts` or `.github/agents`.
6. Present 1-3 options with what each does, install command, and why/why not.
7. Install only after user approval unless they explicitly asked you to install.
8. If no good skill exists, offer to create a `.github/prompts/<name>.prompt.md` workflow for this repo.

Final response must state what was found, whether anything was installed or created, and any follow-up command.
