# Data Model: Full Stack Todo App with Authentication

## Entities

### User
- **Description**: Represents an authenticated user of the system
- **Fields**:
  - id: Unique identifier (UUID/String)
  - email: User's email address (String, unique, required)
  - created_at: Timestamp of account creation (DateTime)
  - updated_at: Timestamp of last update (DateTime)
- **Relationships**: One-to-many with Task entity
- **Validation rules**: Email must be valid format, uniqueness enforced

### Task
- **Description**: Represents a todo item owned by a specific user
- **Fields**:
  - id: Unique identifier (UUID/String)
  - title: Task title/description (String, required)
  - description: Optional detailed description (String, nullable)
  - completed: Completion status (Boolean, default: false)
  - user_id: Foreign key linking to owner user (String/UUID, required)
  - created_at: Timestamp of task creation (DateTime)
  - updated_at: Timestamp of last update (DateTime)
- **Relationships**: Many-to-one with User entity
- **Validation rules**: Title required, user_id must correspond to valid user

## State Transitions

### Task Status
- **States**: Incomplete (completed: false) → Complete (completed: true)
- **Transition**: User marks task as complete/incomplete via PATCH request
- **Rules**: Only task owner can modify status

## Relationships

### User → Task (One-to-Many)
- Each user can own multiple tasks
- Each task belongs to exactly one user
- Deletion of user should cascade delete tasks (considered but rejected - tasks should remain for historical data)
- Foreign key constraint enforces referential integrity