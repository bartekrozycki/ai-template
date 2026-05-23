# Workspace Architecture

The `ai-template` workspace uses a modular, multi-layered layout that enables humans and automated coding agents to collaborate smoothly and traceably. This architectural document outlines the key files, custom agent components, and system conventions.

## Folder Structure

```
├── .github/
│   ├── agents/           # Custom definitions for specialized subagents
│   ├── instructions/     # Contextual behavioral directives applied per resource
│   └── skills/           # System-wide executable procedures for specific tasks
├── docs/
│   └── microservices-io/ # Curated industry-standard patterns for microservices reference
├── engineering/
│   ├── README.md         # Directory of developer-facing skills
│   └── */                # Folder-per-skill containing markdown specs and scaffolding
├── memory-bank/          # Persistent global memory structured for coding agents
│   └── tasks/            # Folder to track discrete work items (TASK###-*.md)
└── scripts/              # Local maintenance scripts and helper utilities
```

## Key Components

### 1. The Autonomous Memory Bank (Brain Protocol)
The `memory-bank/` directory acts as the centralized project information cache. Because LLM sessions are inherently stateless, the Memory Bank serves as a persistent, unified source of truth. As we execute work, we strictly record state changes across files like `active.md`, `progress.md`, and specific task files inside `tasks/`.

Key cross-references to the `engineering/` directory:
- `engineering/README.md` lists all available developer-facing skills.
- Each subdirectory under `engineering/` (e.g. `tdd/`, `diagnose/`, `improve-codebase-architecture/`) contains a `SKILL.md` that defines a repeatable procedure. When a skill is invoked or updated, this architecture doc and `index.md` should be kept in sync with any structural changes.

### 2. Custom Instructions & Agents (`.github/`)
Custom Instructions are context-bound behavior overrides that load at runtime:
- **`brain.instructions.md`**: Imposes rules for interacting with and maintaining the `memory-bank/` files.
- **`caveman.instructions.md`**: Enables token-efficient, ultra-compressed communication (Caveman Mode) to maximize throughput and minimize cost during high-volume sessions.

### 3. Engineering Workflows & Skills (`engineering/`)
Rather than relying on vague prompts, the agent employs repeatable vertical-slice procedures defined as reusable skills (e.g. `tdd`, `improve-codebase-architecture`, and `diagnose`). These skills are self-documenting and integrate seamlessly with developer tooling.

## Tech Stack & Host Tooling
The template runs primarily in macOS environments using VS Code. The development workflow is accelerated by:
- **Shell**: `zsh` with optimized navigation plugins (`fzf`, `fd`, `zoxide`).
- **Search & Inspection**: `rg` (BurntSushi ripgrep) for fast workspace searches, `bat` for code viewing, and `jq`/`yq` for configuration parsing.
- **System Commands**: Node.js and Python for automated scripting and data ingestion.
