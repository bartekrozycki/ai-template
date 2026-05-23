---
agent: "agent"
description: "Mine Copilot chronicles and VS Code chat history for reusable workflow lessons, repeated failure modes, user preferences, prompt patterns, and facts that should be persisted to memory-bank or .github customizations."
argument-hint: "optional focus, e.g. last 7 days gitops, web UI failures, prompt patterns"
---

Analyze Copilot chronicles as a learning source, then persist durable lessons.

Sources to inspect, newest first:
- Current session/debug log when available: `{{VSCODE_TARGET_SESSION_LOG}}`.
- VS Code workspace transcripts: `~/Library/Application Support/Code/User/workspaceStorage/*/GitHub.copilot-chat/transcripts/`.
- VS Code chat session artifacts: `~/Library/Application Support/Code/User/workspaceStorage/*/chatSessions/*.jsonl`.
- Copilot session-store database when available through tools, but do not treat it as complete; it can miss older Agent Mode sessions.
- Existing summaries in `memory-bank/active.md`, `memory-bank/instructions.md`, `memory-bank/progress.md`, and `memory-bank/log.md`.

Safety and privacy:
1. Read chronicles only to extract workflow lessons and project facts.
2. Never print secrets, tokens, kubeconfig values, tfvars contents, private customer/user data, or long raw chat transcripts.
3. Summarize patterns; quote only short non-sensitive prompt snippets when needed.
4. Do not persist noisy one-off complaints unless they reveal a repeatable preference, failure mode, or workflow rule.
5. If a chronicle contradicts current code or brain, verify against source files before persisting.

Mining workflow:
1. Define the scope: date range, service area, or workflow focus. Default to recent sessions if none is provided.
2. Find high-signal sessions: repeated prompts, corrections from the user, failed commands, reruns, missing proof, wrong repo boundary, forgotten validation, or successful reusable procedures.
3. Extract lessons into categories:
   - user preferences
   - prompt routing and agent selection
   - repo/service boundaries
   - validation/deploy proof
   - recurring bugs or gotchas
   - candidate prompt/agent/instruction improvements
4. Decide destination:
   - durable workflow lesson -> `memory-bank/instructions.md`
   - current focus/status -> `memory-bank/active.md` or `memory-bank/progress.md`
   - domain mechanics -> matching brain wiki page
   - repeated workflow -> `.github/prompts/*.prompt.md`
   - always-on behavior -> `.github/copilot-instructions.md` or scoped `.github/instructions/*.instructions.md`
5. Apply only concise, durable updates. Keep one fact in one home.
6. Append `memory-bank/log.md` entry: `## [YYYY-MM-DD] learned | Copilot chronicles <focus>`.

Final response must include:
- chronicle sources inspected
- date/focus scope
- lessons persisted and files changed
- lessons intentionally not persisted
- validation performed
