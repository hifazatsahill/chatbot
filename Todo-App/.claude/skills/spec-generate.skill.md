---
name: spec-generate
description: Generate a comprehensive specification for a feature
---

Generate a detailed specification for a feature using the spec-writer agent.

## Usage
```
/spec-generate "feature description" [--phase <phase>]
```

## Examples
```
/spec-generate "User authentication with JWT"
/spec-generate "Task CRUD operations" --phase "Phase I"
```

## What it does
- Invokes the spec-writer agent
- Creates comprehensive requirements, acceptance criteria, and test cases
- Saves spec to `specs/<feature>/spec.md`
- Follows SDD methodology
- Ensures specs are testable and complete

## Requirements
- Feature description (required)
- Phase (optional, defaults to current phase)
- Existing project context in `.specify/`
