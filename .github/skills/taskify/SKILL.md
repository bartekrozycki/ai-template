---
name: taskify
description: "Convert bigger Nokoma requests into tracked memory-bank tasks before implementation. Use for deliver it, go for it, multi-step features/fixes, cross-service changes, or work that must update active/progress/log."
argument-hint: "feature/fix/request"
---

# Taskify

For non-trivial work, create or use a `memory-bank/tasks/TASK###-*.md` task before implementation.

Workflow:
1. Read brain core pages and `memory-bank/tasks/_index.md`.
2. Normalize the request: goal, repos/areas, constraints, validation, deliverable.
3. Ask one focused question only if ambiguous enough to be unsafe.
4. Create/register the task with plan, subtasks, and log.
5. Execute with task-runner discipline: update status before drift, verify each subtask, update active/progress/log when done.
6. If chat-api contract changes, run contract sync before marking done.

Large infra/observability/dashboard tasks need an edit map before patching.
