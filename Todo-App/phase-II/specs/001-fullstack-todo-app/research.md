# Research: Full Stack Todo App with Authentication

## Decision: Tech Stack Selection
**Rationale**: Selected Next.js 16+ for frontend, FastAPI for backend, SQLModel for ORM, and Neon PostgreSQL for database based on requirements for modern web application with strong typing, developer experience, and scalability. Better Auth was chosen for authentication due to its JWT support and Next.js integration.

**Alternatives considered**:
- Frontend: React + Vite, Vue.js, Angular - Next.js chosen for built-in routing and SSR capabilities
- Backend: Express.js, Django, Flask - FastAPI chosen for automatic API documentation and async support
- Database: SQLite, MySQL, MongoDB - Neon PostgreSQL chosen for serverless scalability and SQLModel compatibility
- Auth: Auth0, Firebase Auth, Supabase Auth - Better Auth chosen for open-source nature and tight Next.js integration

## Decision: Authentication Flow
**Rationale**: JWT-based authentication with Better Auth issuing tokens that are validated by FastAPI middleware ensures secure, stateless authentication flow. The shared BETTER_AUTH_SECRET ensures consistency between frontend and backend.

**Alternatives considered**:
- Session-based authentication - rejected for scalability concerns
- OAuth providers only - rejected as email/password is required per spec
- Different JWT libraries - Better Auth provides integrated solution

## Decision: Data Isolation Strategy
**Rationale**: Implementing user_id foreign key relationships in SQLModel and enforcing user_id matching in JWT token ensures strict data isolation at both database and application layers.

**Alternatives considered**:
- Separate databases per user - rejected for complexity and cost
- Application-level filtering only - rejected for lack of database-level protection
- Row-level security - rejected for complexity in initial implementation

## Decision: API Design Pattern
**Rationale**: RESTful endpoints with user_id in path (e.g., /api/{user_id}/tasks) combined with JWT validation ensures both security and clear resource identification.

**Alternatives considered**:
- GraphQL - rejected for complexity in initial implementation
- User-id in headers - rejected for REST anti-pattern
- Global task endpoints with filters - rejected for security concerns