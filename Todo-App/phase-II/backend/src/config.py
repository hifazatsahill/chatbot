from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    # Database settings
    DATABASE_URL: str = "sqlite:///./todo_app.db"

    # JWT settings
    JWT_SECRET_KEY: str = "your-super-secret-jwt-key-here-make-sure-it-is-at-least-32-characters-long"
    JWT_ALGORITHM: str = "HS256"
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # Better Auth settings
    BETTER_AUTH_SECRET: str = "your-better-auth-secret"
    NEXT_PUBLIC_BETTER_AUTH_URL: str = "http://localhost:3000"

    class Config:
        env_file = ".env"


settings = Settings()