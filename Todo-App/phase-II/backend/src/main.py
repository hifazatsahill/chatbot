from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api.auth import router as auth_router
from .api.tasks import router as tasks_router
from .core.database import create_db_and_tables


def create_app() -> FastAPI:
    app = FastAPI(
        title="Todo App API",
        description="Secure full-stack todo application with JWT-based authentication",
        version="1.0.0"
    )

    # Add CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # In production, change this to your frontend domain
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Include API routers
    app.include_router(auth_router)
    app.include_router(tasks_router)

    # Create database tables
    @app.on_event("startup")
    def startup_event():
        create_db_and_tables()

    @app.get("/")
    def read_root():
        return {"message": "Welcome to the Todo App API"}

    return app


app = create_app()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)