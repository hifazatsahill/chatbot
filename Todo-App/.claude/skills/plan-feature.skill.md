---
name: plan-feature
description: Generate architectural plan for a feature
---

Create a detailed architectural plan for implementing a feature.

## Usage
```
/plan-feature "feature description" [--phase <phase>]
```

## Examples
```
/plan-feature "User authentication with JWT"
/plan-feature "AI chatbot integration" --phase "Phase III"
```

## What it does
- Invokes the appropriate specialist agents
- Generates comprehensive architecture plan including:
  - Scope and dependencies
  - Key decisions and rationale
  - Interfaces and API contracts
  - Non-functional requirements (NFRs)
  - Data management strategy
  - Operational readiness
  - Risk analysis
  - Implementation tasks
- Identifies ADR opportunities
- Saves plan to `specs/<feature>/plan.md`

## Requirements
- Feature specification must exist (`specs/<feature>/spec.md`)
- Project context and constitution defined
- Clear understanding of phase constraints

## Output
- Architectural plan with step-by-step implementation
- Technology choices with trade-offs
- Integration points
- Performance, security, and reliability considerations
- Risk mitigation strategies
