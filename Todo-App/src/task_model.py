"""Task entity for Phase I Console App."""
from dataclasses import dataclass
from typing import Literal


@dataclass
class Task:
    """Represents a todo task in the console application."""
    id: int
    title: str
    description: str
    status: Literal["pending", "completed"]
    created_at: str = None

    def __post_init__(self):
        """Initialize default values and validate status."""
        if self.created_at is None:
            from datetime import datetime
            self.created_at = datetime.now().isoformat()

        if self.status not in ["pending", "completed"]:
            raise ValueError(f"Invalid status: {self.status}")

    def get_status_indicator(self) -> str:
        """Get status indicator symbol for display."""
        return "✓" if self.status == "completed" else "○"

    def is_complete(self) -> bool:
        """Check if task is completed."""
        return self.status == "completed"

    def mark_complete(self) -> None:
        """Mark task as completed."""
        self.status = "completed"

    def mark_incomplete(self) -> None:
        """Mark task as pending."""
        self.status = "pending"
