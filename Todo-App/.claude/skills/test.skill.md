---
name: test
description: Run tests and validate implementation
---

Run tests for the Todo project using the todo-tester agent.

## Usage
```
/test [--type <type>] [--feature <feature>]
```

## Options
- `--type`: Test type (unit, integration, e2e, all) - default: all
- `--feature`: Specific feature to test - default: all features

## Examples
```
/test
/test --type unit
/test --type e2e --feature authentication
```

## What it does
- Invokes the todo-tester agent
- Runs appropriate test suite
- Validates against specifications
- Reports test results and coverage
- Identifies bugs and integration issues

## Requirements
- Project must be in testable state
- Tests must be written or exist
- Spec files for validation reference
