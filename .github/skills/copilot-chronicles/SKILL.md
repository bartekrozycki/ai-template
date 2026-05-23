---
name: copilot-chronicles
description: "Mine Copilot chronicles and VS Code chat history for reusable workflow lessons, repeated failure modes, user preferences, prompt patterns, and facts that should be persisted to memory-bank or .github customizations."
argument-hint: "optional focus or date range"
---

# Copilot Chronicles

Use local Copilot history as learning evidence, not raw truth.

Sources, newest first:
- Current session/debug log when available: `{{VSCODE_TARGET_SESSION_LOG}}`.
- `~/Library/Application Support/Code/User/workspaceStorage/*/GitHub.copilot-chat/transcripts/`.
- `~/Library/Application Support/Code/User/workspaceStorage/*/chatSessions/*.jsonl`.
- Session-store tools when available, but do not treat the DB as complete.
- Existing brain summaries in `memory-bank/`.

Safety:
- Never print raw transcripts, secrets, state contents, tfvars values, kubeconfig material, tokens, or private data.
- Quote only short non-sensitive prompt snippets when necessary.
- Verify lessons against code/brain before persisting.
- Persist durable patterns only; skip one-off noise.

Workflow:
1. Define scope: date range, service, or failure pattern. Default recent sessions.
2. Find high-signal sessions: user corrections, repeated prompts, failed commands, forgotten proof, wrong repo boundaries, successful reusable workflows.
3. Extract lessons by category: preferences, routing, repo boundaries, validation/deploy proof, gotchas, prompt/agent improvements.
4. Codify deterministic truth: Seek patterns where LLM guesswork or manual CLI execution is fragile. Design and implement shell scripts, Python scripts, or Makefile targets in scripts/ directories to automate verification, information gathering, or environment setup, ensuring verifiable/deterministic workflows.
5. Write to the right home: memory-bank/instructions.md, relevant wiki, .github/prompts, .github/agents, scoped instructions, or custom automation scripts.
6. Append memory-bank/log.md: ## [YYYY-MM-DD] learned | Copilot chronicles <focus>
