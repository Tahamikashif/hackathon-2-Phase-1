"""
Task model for the todo application.

This module defines the Task dataclass with validation for the todo application.
"""
from dataclasses import dataclass
from datetime import datetime


@dataclass
class Task:
    """
    Represents a single todo item in the system.
    
    Attributes:
        id: Unique identifier for the task (auto-generated)
        title: Brief description of the task (1-100 characters)
        description: Detailed information about the task (optional, 0-500 characters)
        status: Completion status (True = complete, False = incomplete)
        created_at: Time when the task was created
    """
    id: int
    title: str
    description: str
    status: bool  # True for complete, False for incomplete
    created_at: datetime

    def __post_init__(self):
        """
        Validates the Task attributes after initialization.
        
        Raises:
            ValueError: If any attribute doesn't meet the required constraints
        """
        # Validate ID
        if not isinstance(self.id, int) or self.id <= 0:
            raise ValueError("ID must be a positive integer")
        
        # Validate title
        if not (1 <= len(self.title) <= 100):
            raise ValueError("Title must be between 1 and 100 characters")
        
        # Validate description
        if len(self.description) > 500:
            raise ValueError("Description must be 500 characters or less")