---
agent: "agent"
description: Create a new task file in memory-bank/tasks/ and register it in tasks/_index.md.
---

Create a new brain task.

Inputs to gather (ask if missing):
- Task title (short, action-oriented).
- Original user request (verbatim or paraphrased).
- Normalized working brief: goal, repos/areas, constraints, validation proof, deliverable.
- Initial plan (3–7 bullets).
- Initial subtasks (table rows).

Steps:
1. Read `memory-bank/tasks/_index.md` to determine the next `TASK###` ID.
2. Create `memory-bank/tasks/TASK###-<kebab-name>.md` using this template:

```markdown
# TASK### - <Name>

**Status:** Pending
**Created:** <YYYY-MM-DD>
**Updated:** <YYYY-MM-DD>

## Request
<original request>

## Working Brief
- Goal: ...
- Areas: ...
- Constraints: ...
- Validation: ...
- Deliverable: ...

## Plan
- ...

## Subtasks
| ID | Description | Status | Notes |
|----|-------------|--------|-------|
| 1 | ... | Not Started | |

## Log
### <YYYY-MM-DD>
- Task created.
```

3. Add a row to `memory-bank/tasks/_index.md` under the appropriate status section.
4. Append to `memory-bank/log.md`: `## [YYYY-MM-DD] task | created TASK### <name>`.
5. Confirm the new path back to the user.
