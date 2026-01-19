# Quickstart Guide: Full Stack Todo App with Authentication

## Prerequisites

- Node.js 18+ (for frontend)
- Python 3.11+ (for backend)
- PostgreSQL-compatible database (Neon recommended)
- Git

## Setup Instructions

### 1. Environment Configuration

```bash
# Copy environment files
cp .env.example .env
# Update the following values in .env:
# - DATABASE_URL: Your Neon PostgreSQL connection string
# - BETTER_AUTH_SECRET: Random secret for JWT signing
# - NEXT_PUBLIC_BETTER_AUTH_URL: Base URL for auth (usually http://localhost:3000)
```

### 2. Backend Setup

```bash
cd backend
pip install -r requirements.txt
# Set up database (using Alembic migrations)
alembic upgrade head
# Run the backend server
uvicorn main:app --reload
```

### 3. Frontend Setup

```bash
cd frontend
npm install
# Run the development server
npm run dev
```

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login existing user
- `GET /api/auth/me` - Get current user info

### Tasks (require authentication)
- `GET /api/{user_id}/tasks` - Get user's tasks
- `POST /api/{user_id}/tasks` - Create new task
- `GET /api/{user_id}/tasks/{id}` - Get specific task
- `PUT /api/{user_id}/tasks/{id}` - Update task
- `DELETE /api/{user_id}/tasks/{id}` - Delete task
- `PATCH /api/{user_id}/tasks/{id}/complete` - Toggle task completion

## Development

### Running Tests
```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

### Building for Production
```bash
# Frontend
cd frontend
npm run build

# Backend (containerized)
docker build -t todo-backend .
```