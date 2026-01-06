---
name: create-adr
description: Create an Architecture Decision Record for significant decisions
---

Document an architectural decision with reasoning, alternatives, and consequences.

## Usage
```
/create-adr "decision-title"
```

## What it does
- Creates a new ADR file in `history/adr/`
- Captures the context and decision
- Documents alternatives considered
- Lists consequences (positive and negative)
- Maintains traceability to related specs and plans

## ADR Structure
```markdown
# ADR-XXX: Decision Title

## Status
Proposed | Accepted | Deprecated | Superseded

## Context
Why is this change being made? What problem is it solving?

## Decision
What are we actually doing? What is the change?

## Consequences
What becomes easier or more difficult? What happens when we deploy?

## Alternatives Considered
What other approaches were explored? Why were they rejected?

## Related
- Specs: links to related specs
- ADRs: links to related ADRs
```

## When to Create ADRs
Create ADRs for decisions that:
- Have long-term consequences
- Affect system architecture
- Have multiple viable alternatives
- Are cross-cutting and influence system design

## Examples
```
/create-adr "Use FastAPI for backend framework"
/create-adr "PostgreSQL as primary database"
/create-adr "JWT-based authentication strategy"
```

## Requirements
- Clear architectural decision already made
- Alternatives considered documented
- Consequences understood
- Related specs or plans exist
