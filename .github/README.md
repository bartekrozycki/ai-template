# Copilot Customizations

This folder configures how GitHub Copilot / VS Code Chat behave in this repo — an AI-first engineering workspace and gold-standard scaffold for agent workflows.

## Layout

```
.github/
  copilot-instructions.md           # Global, always loaded — the contract
  instructions/
    brain.instructions.md            # applyTo: memory-bank/**
    caveman.instructions.md          # applyTo: ** (terse communication mode)
  prompts/
    lint-brain.prompt.md             # /lint-brain
    update-brain.prompt.md           # /update-brain
    add-task.prompt.md               # /add-task
    taskify.prompt.md                # /taskify
    find-skills.prompt.md            # /find-skills
    caveman.prompt.md                # /caveman
    copilot-chronicles.prompt.md     # /copilot-chronicles
    session-retrospective.prompt.md  # /session-retrospective
    upgrade-copilot-workflows.prompt.md # /upgrade-copilot-workflows
  skills/
    caveman/SKILL.md                 # Ultra-compressed communication mode
    find-skills/SKILL.md             # Discover and install agent skills
    github-release/SKILL.md          # End-to-end GitHub release workflow
    grill-with-docs/SKILL.md         # Stress-test plans against domain docs
    improve-codebase-architecture/SKILL.md  # Architecture deepening
    copilot-chronicles/SKILL.md      # Mine session history for durable lessons
    session-retrospective/SKILL.md   # Post-session cleanup and memory update
    taskify/SKILL.md                 # Convert requests into tracked tasks
    tdd/SKILL.md                     # Red-green-refactor TDD loop
    triage/SKILL.md                  # Issue triage state machine
  agents/
    brain-keeper.agent.md            # Steward of memory-bank/
    engineer.agent.md                # General engineering persona
    expert-github-actions.agent.md   # CI/CD and GitHub Actions specialist
```

## How it works

- **`copilot-instructions.md`** is loaded for every chat turn. Keep it short — it's the contract.
- **`instructions/*.instructions.md`** are loaded automatically when files matching their `applyTo` glob are part of the conversation context.
- **`prompts/*.prompt.md`** are explicit slash-command workflows you invoke from the chat input.
- **`skills/*/SKILL.md`** are repo-local skills: auto-discovered domain playbooks. Prefer these for natural-language triggers and durable workflow knowledge that should travel with the repo.
- **`agents/*.agent.md`** are [VS Code custom agents](https://code.visualstudio.com/docs/copilot/customization/custom-agents) — focused personas with constrained tool sets and explicit guardrails.

## Prompt routing

| Intent | Use |
|--------|-----|
| Bigger feature/fix or terse "deliver it" | `taskify` skill or `/taskify` |
| Plan stress-test before coding | `grill-with-docs` skill |
| Architecture improvement opportunities | `improve-codebase-architecture` skill |
| TDD feature/fix workflow | `tdd` skill |
| Issue triage and management | `triage` skill |
| GitHub release end-to-end | `github-release` skill |
| Skill discovery/install decisions | `find-skills` skill or `/find-skills` |
| Ultra-short communication | `caveman` skill or `/caveman` |
| Mine past Copilot sessions for durable lessons | `copilot-chronicles` skill or `/copilot-chronicles` |
| Close a complex session with learning cleanup | `session-retrospective` skill or `/session-retrospective` |
| Improve `.github` customizations | `upgrade-copilot-workflows` skill or `/upgrade-copilot-workflows` |

## Memory-bank

The `memory-bank/` directory is the persistent source of truth across sessions. Follow `brain.instructions.md` when reading or writing it.

| File | Purpose |
|------|---------|
| `project.md` | Strategy and goals |
| `architecture.md` | Structural decisions |
| `index.md` | Catalog of all assets |
| `instructions.md` | Agent preferences |
| `active.md` | Current sprint / next steps |
| `progress.md` | Completed milestones |
| `log.md` | Append-only timeline |

## Copilot chronicles

Use `/copilot-chronicles` when recent Copilot sessions should teach future agents. Mines VS Code chat/session artifacts and writes only verified durable lessons into `memory-bank/` or `.github/` customization files. Do not paste raw transcripts or secret-bearing files into docs or chat.

## Source of truth

`memory-bank/` is the project brain — single source of truth for build commands, conventions, gotchas, architectural decisions, and feature mechanics. The instructions files here are thin pointers to it. When in doubt, update the brain.

## Delivery workflow

For terse prompts like "deliver it", "go for it", or "deploy", normalize the ask into a working brief before editing: goal, repos/areas, constraints, validation proof, and deliverable. For large infra/observability/dashboard work, create an edit map before patching and finish with proof: changed files, commands with exit status, rollout/sync checks, state-file handling, and remaining risk.

## Adding a new instruction, prompt, or agent

1. Decide the right surface:
  - **Scoped knowledge** that should auto-attach by path → `instructions/*.instructions.md` (`applyTo: '<glob>'`).
  - **Repeatable workflow** invoked by the user → `prompts/*.prompt.md` (`agent: "agent"`).
  - **Nokoma-specific skill behavior** → repo-local `skills/<name>/SKILL.md`; add a matching prompt only when a slash-command entrypoint helps.
  - **Cross-workspace skill behavior** → user-level `~/.agents/skills/<name>/SKILL.md`.
  - **Focused persona** with a constrained toolset for a recurring kind of subtask → `agents/*.agent.md` (`description:` + `tools: [...]`).
2. Keep it terse — it's read by an LLM, not browsed by humans.
3. If it documents project knowledge, also update the matching `memory-bank/` page.
4. Define guardrails explicitly in agents — what the agent must NOT do is as important as what it does.
