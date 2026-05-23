---
agent: "agent"
description: Convert a bigger request into a memory-bank task, then execute it with task-runner discipline.
argument-hint: feature/fix/request to taskify and execute
---

Treat the user's prompt after `/taskify` as the work request.

Goal: bigger work must become a tracked `memory-bank/tasks/TASK###-*.md` task before implementation, then be executed using the `task-runner` workflow so code, task status, `active.md`, `progress.md`, and `log.md` stay aligned.

Steps:
1. Read `memory-bank/index.md`, `active.md`, `instructions.md`, `progress.md`, and `memory-bank/tasks/_index.md`.
2. Normalize the request into a working brief before task creation:
   - goal
   - repos/areas
   - constraints and forbidden actions
   - validation/deploy proof expected
   - final deliverable
3. If the request is too ambiguous to plan safely, ask one focused clarification question. Otherwise continue.
4. Create the next task file at `memory-bank/tasks/TASK###-<kebab-name>.md` using the existing task template and include:
   - original request
   - normalized working brief
   - short implementation plan
   - concrete subtasks with statuses
   - initial log entry
5. Register the task in `memory-bank/tasks/_index.md`.
6. Append `## [YYYY-MM-DD] task | created TASK### <name>` to `memory-bank/log.md`.
7. Execute exactly that task using the rules from `.github/agents/task-runner.agent.md`:
   - work subtasks top-to-bottom
   - mark each subtask complete only after verification
   - update the task log as reality changes
   - keep scope limited to the task unless the task explicitly requires cross-service work
8. If the task changes any chat-api public contract, automatically run the sync-contract workflow before marking the task done. Contract changes include:
   - FastAPI route/request/response schema changes
   - OpenAPI-visible DTO changes
   - SSE event name/order/payload changes
   - agent tool argument or payload changes used by web
   Use `http://localhost:8081/openapi.json` by default; if the app is not running, ask for the URL/spec path instead of skipping the sync.
9. When done, update:
   - task status and subtasks
   - `memory-bank/tasks/_index.md`
   - `memory-bank/active.md`
   - `memory-bank/progress.md`
   - `memory-bank/log.md`
10. Report the task path, what shipped, commands run with exit status, deploy/rollout proof when relevant, whether contract sync ran, changed files, and any follow-ups.

Guardrails:
- Do not skip task creation for multi-step implementation work.
- Do not silently drift from the task file; update it first if the plan changes.
- Do not mark a chat-api contract-changing task complete until the web OpenAPI spec/types are synced or the user explicitly blocks/defer the sync.
- Do not run destructive commands, push, or force-push unless the user explicitly confirms.
- For large infra/observability/dashboard tasks, write an edit map in the task before patching: files, intended changes, validation, rollback/cleanup, and generated/state files.
