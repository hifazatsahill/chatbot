---
name: create-tasks
description: Generate actionable, dependency-ordered tasks from plans
---

Generate a detailed tasks.md file from architectural plans for implementation.

## Usage
```
/create-tasks "feature name"
```

## What it does
- Invokes the Plan agent or appropriate specialist
- Reads existing plan and spec files
- Generates dependency-ordered task list
- Creates testable tasks with acceptance criteria
- Saves to `specs/<feature>/tasks.md`

## Task Structure
Each task includes:
- **ID**: Sequential task identifier
- **Title**: Brief description
- **Dependencies**: IDs of prerequisite tasks
- **Acceptance Criteria**: Testable conditions
- **Estimated Effort**: Implementation complexity
- **Owner**: Agent type responsible (e.g., python-cli-expert, nextjs-frontend-architect)
- **Status**: pending | in-progress | completed
- **Test Cases**: Specific tests to validate

## Examples
```
/create-tasks task-crud
/create-tasks authentication
```

## Requirements
- Feature spec exists (`specs/<feature>/spec.md`)
- Feature plan exists (`specs/<feature>/plan.md`)
- Clear definition of feature boundaries

## Output Format
```markdown
# Tasks for <Feature Name>

## Task 1: [Task Title]
**Status:** pending
**Dependencies:** None
**Owner:** <agent-type>
**Acceptance Criteria:**
- [ ] Criteria 1
- [ ] Criteria 2

**Test Cases:**
- Test case 1
- Test case 2
```
