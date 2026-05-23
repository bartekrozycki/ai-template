# Nokoma Object Storage — Copilot Instructions

## Project Purpose

This workspace is `ai-template`: a gold-standard scaffolding environment for agent-first software engineering. It hosts reusable skills, memory-bank protocols, microservices reference docs, and Copilot customizations. Work here is primarily **meta-engineering** — building and improving the AI workflow itself.

## Memory-Bank Protocol

The `memory-bank/` directory is the persistent source of truth for all sessions. Follow `brain.instructions.md` strictly when reading or writing it.

- **Before starting complex work**: read `memory-bank/active.md` and `memory-bank/progress.md` for context.
- **After completing work**: update `active.md` (next steps), `progress.md` (milestones), and append to `log.md`.
- File roles: `project.md` (strategy), `architecture.md` (structure), `index.md` (catalog), `instructions.md` (agent preferences), `active.md` (current sprint), `progress.md` (completed work), `log.md` (timeline).
- Never overwrite `log.md` — always append.

## Engineering Skills

Skills live in `.github/skills/`. Before implementing a workflow, check if a skill already exists.

## Code Conventions

- **Shell**: zsh on macOS. Use `rg` for search, `fd` for file finding, `jq`/`yq` for JSON/YAML parsing, `bat` for viewing.
- **Documentation**: Prefer linking to existing docs over embedding. Keep markdown files concise and scannable.
- **Customization files**: `.instructions.md` for always-on rules, `.prompt.md` for single tasks, `SKILL.md` for multi-step workflows, `.agent.md` for specialized subagents.

## Architecture Decisions

See `memory-bank/architecture.md` for structural context. Consult `docs/microservices-io/` when designing distributed systems — it contains curated industry patterns.

## Tone & Communication

Caveman mode is active by default per `caveman.instructions.md`. Terse, fragment-based responses. Drop filler. Technical precision preserved. Switch off with "normal mode".

## What NOT to Do

- Do not add features beyond what was asked.
- Do not create new markdown docs to record changes unless explicitly requested.
- Do not use both `copilot-instructions.md` and `AGENTS.md` — this file is the single source.
- Do not ask for confirmation before reversible actions — act, then report.
