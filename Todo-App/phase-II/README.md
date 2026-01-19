# Todo Full-Stack Web Application

Secure full-stack todo application with JWT-based authentication using Better Auth, Next.js frontend, FastAPI backend, and Neon PostgreSQL database. The system ensures strict user isolation where each user can only access their own tasks.

## Features

- User registration and authentication with JWT tokens
- Secure todo management (Create, Read, Update, Delete)
- User data isolation - each user can only access their own tasks
- Modern web technologies: Next.js 16+, FastAPI, SQLModel, Neon PostgreSQL

## Tech Stack

- **Frontend**: Next.js 16+ with TypeScript
- **Backend**: Python FastAPI
- **Database**: Neon Serverless PostgreSQL
- **Authentication**: JWT-based with custom middleware
- **ORM**: SQLModel
- **UI Framework**: Tailwind CSS

## Prerequisites

- Node.js 18+
- Python 3.11+
- PostgreSQL-compatible database (Neon recommended)

## Setup Instructions

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Install Python dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables by copying `.env.example` to `.env`:
```bash
cp .env.example .env
```

4. Update the `.env` file with your database URL and JWT secret:
```env
DATABASE_URL="postgresql://username:password@localhost:5432/todo_app"
JWT_SECRET_KEY="your-super-secret-jwt-key-here-make-sure-it-is-at-least-32-characters-long"
```

5. Run the backend server:
```bash
python -m src.main
```

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Run the development server:
```bash
npm run dev
```

## API Endpoints

### Authentication Routes

- `POST /api/auth/register` - Register a new user
- `POST /api/auth/login` - Authenticate user and return JWT
- `GET /api/auth/me` - Get current user profile

### Task Management Routes

- `GET /api/{user_id}/tasks` - Get all tasks for authenticated user
- `POST /api/{user_id}/tasks` - Create a new task
- `GET /api/{user_id}/tasks/{id}` - Get a specific task
- `PUT /api/{user_id}/tasks/{id}` - Update a task
- `DELETE /api/{user_id}/tasks/{id}` - Delete a task
- `PATCH /api/{user_id}/tasks/{id}/complete` - Toggle task completion

## Security Features

- JWT-based authentication for all protected endpoints
- User ID validation to ensure data isolation
- Input validation for all API requests
- Password hashing with bcrypt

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

### Database Migrations
```bash
# Using Alembic for database migrations
cd backend
alembic revision --autogenerate -m "Migration message"
alembic upgrade head
```

## Environment Variables

The application requires the following environment variables:

- `DATABASE_URL`: Connection string for the PostgreSQL database
- `JWT_SECRET_KEY`: Secret key for JWT token signing (at least 32 characters)
- `JWT_ALGORITHM`: Algorithm used for JWT signing (default: HS256)
- `JWT_ACCESS_TOKEN_EXPIRE_MINUTES`: Token expiration time in minutes (default: 30)

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License.