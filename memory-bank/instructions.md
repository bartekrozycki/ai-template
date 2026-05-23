# Workspace Instructions & Preferences

This document captures learned patterns, environment gotchas, and workspace conventions to accelerate engineering efficiency.

## Workspace Conventions & Flow

1. **Incremental Vertical Slices:** When designing additions, create the smallest cohesive, testable block possible. Work horizontally across tiers if necessary, but keep vertical code footprints tiny.
2. **Follow Instructions Files:** Let behavioral instructions under `.github/instructions/` govern specific domains (e.g. `brain.instructions.md` for memory banks, `caveman.instructions.md` for conversational compression).
3. **Formal Memory Bank, Adaptive Chat:** Keep `memory-bank/` records written in readable, professional English prose, even when conversation shifts into ultra-compressed "Caveman Mode".

## Environment & Handshake Preferances

- **Developer Host:** macOS under `/bin/zsh`, using Homebrew (`/opt/homebrew`).
- **Standard Tools Ready:**
  - Modern CLI search: `rg` (ripgrep), `fd` (find replacement).
  - Terminal formatting: `bat` (cat with syntax highlighting), `eza` (modern ls replacement).
  - Shell integrations: `fzf` (fuzzy finder), `zoxide` (smart cd).
  - Parsing & Editing: `jq`, `yq`, `sd`.
  - Deployment & Local Containers: `podman`, `kubectl`, `helm`, `terraform`, `k9s`, `stern`.
- **Command execution rule:** For async-running servers/services, use `mode: 'async'`. For short programs or simple sync commands, use `mode: 'sync'` with generous timeouts relative to size.

## Brain Updates

- **Automatic Writeback:** Record crucial workspace modifications or milestones as soon as they stabilize.
- **Log Cadence:** Keep the chronological log entries concise. Every update to a memory bank file should be backed by a brief entry in `log.md`.
