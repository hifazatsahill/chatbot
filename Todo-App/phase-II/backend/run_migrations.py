#!/usr/bin/env python
"""
Script to run database migrations using SQLAlchemy and Alembic programmatically
"""

import asyncio
import os
from sqlalchemy import create_engine
from alembic.config import Config
from alembic import command
from sqlmodel import SQLModel

# Add the current directory to the path so we can import our models
import sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config import settings

def run_migrations():
    # Create an Alembic config object
    alembic_cfg = Config("alembic.ini")

    # Set the database URL dynamically
    alembic_cfg.set_main_option("sqlalchemy.url", settings.DATABASE_URL)

    print(f"Running migrations with database URL: {settings.DATABASE_URL}")

    # Run the upgrade to the latest version
    command.upgrade(alembic_cfg, "head")
    print("Migrations completed successfully!")

if __name__ == "__main__":
    run_migrations()