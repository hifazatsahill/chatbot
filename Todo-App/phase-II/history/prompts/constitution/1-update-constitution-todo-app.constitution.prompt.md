---
id: 1
title: update-constitution-todo-app
stage: constitution
date: 2026-01-15
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: 002-fullstack-web
user: user
command: /sp.constitution
labels: [constitution, todo-app, fullstack]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
---

## Prompt

```
/sp.constitution

Project: Phase II Hackathon – Todo Full-Stack Web Application
Scope: Full System (Frontend, Backend, Authentication, Database)

Core principles:
- Spec-driven, agentic development (no manual coding)
- Security-first architecture for multi-user systems
- Clear separation of concerns between frontend, backend, and auth
- Data correctness, consistency, and isolation per user
- Production-grade API and authentication behavior

Key standards:
- Follow RESTful API design with correct HTTP methods and status codes
- Every request must be authenticated using JWT (except signup/signin)
- User identity must be verified on both frontend and backend
- All task operations must enforce ownership by authenticated user
- Inputs must be validated and errors handled safely and consistently
- Frontend must only display and modify authenticated user data

Constraints:
- Frontend: Next.js 16+ (App Router)
- Backend: Python FastAPI
- ORM: SQLModel
- Database: Neon Serverless PostgreSQL
- Authentication: Better Auth (JWT-based)
- Shared secret for JWT signing and verification via environment variables
- Development workflow must follow:
  Spec → Plan → Tasks → Implementation (via Claude Code only)
- No manual coding allowed outside the agentic workflow

Security requirements:
- Never store plaintext passwords
- JWT tokens must be verified on every protected API request
- Requests without valid JWT must return 401 Unauthorized
- Backend must not trust client-provided user IDs without token verification
- Task ownership must be enforced at query level

Integration rules:
- Frontend must attach JWT token to every API request
- Backend must extract and verify JWT via middleware
- User ID from JWT must match user_id in API routes
- Frontend and backend must share the same BETTER_AUTH_SECRET

Success criteria:
- Users can securely sign up and sign in
- Each user can only see and manage their own tasks
- All CRUD task operations work end-to-end
- Data persists reliably in Neon PostgreSQL
- Frontend, backend, and auth
```

## Response snapshot

Updated the project constitution file (.specify/memory/constitution.md) with specific principles and guidelines for the Phase II Hackathon Todo Full-Stack Web Application. The new constitution includes:

- 6 core principles covering spec-driven development, security-first architecture, separation of concerns, data correctness, production-grade behavior, and end-to-end integration
- Key standards for RESTful API design, authentication, user identity verification, and data handling
- Technical constraints specifying Next.js 16+, Python FastAPI, SQLModel, Neon PostgreSQL, and Better Auth
- Security requirements for password handling, JWT verification, and user data isolation
- Integration rules for frontend/backend authentication sharing
- Success criteria for user authentication and task management functionality

## Outcome

- ✅ Impact: Updated constitution to guide Todo App development with security-first, spec-driven approach
- 🧪 Tests: No tests needed for constitution update
- 📁 Files: Modified .specify/memory/constitution.md with new principles and guidelines
- 🔁 Next prompts: Ready to proceed with spec, plan, and task generation for the Todo App
- 🧠 Reflection: Constitution now properly defines the development approach and constraints for the full-stack Todo application

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Not applicable
- Prompt variant (if applicable): Not applicable
- Next experiment (smallest change to try): Begin spec generation for the Todo App