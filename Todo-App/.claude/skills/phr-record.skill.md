---
name: phr-record
description: Record a Prompt History Record for traceability
---

Create a Prompt History Record (PHR) for the current interaction or a specific event.

## Usage
```
/phr-record [--stage <stage>] [--feature <feature>]
```

## Options
- `--stage`: Stage type (spec, plan, tasks, red, green, refactor, explainer, misc, general, constitution)
- `--feature`: Feature name (required for feature stages)

## Stages
- **constitution**: Constitution-related prompts
- **spec**: Specification creation/refinement
- **plan**: Architecture planning
- **tasks**: Task generation
- **red**: Implementation (code changes)
- **green**: Testing and validation
- **refactor**: Code refactoring
- **explainer**: Explanations and documentation
- **misc**: Miscellaneous
- **general**: General prompts (no feature context)

## What it does
- Records the current user prompt verbatim
- Captures assistant response
- Includes metadata (ID, date, model, branch, user)
- Links to related artifacts (spec, ADR, PR)
- Lists modified files and tests
- Saves to `history/prompts/<route>/<ID>-<slug>.<stage>.prompt.md`

## Routing
- Constitution → `history/prompts/constitution/`
- Feature stages → `history/prompts/<feature>/`
- General → `history/prompts/general/`

## Example
```
/phr-record --stage spec --feature authentication
```

## Requirements
- User prompt available
- Assistant response generated
- Current branch identified
