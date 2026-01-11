"""
TodoService for managing tasks in the todo application.

This module implements the business logic for managing tasks in the todo application.
"""
from datetime import datetime
from typing import Dict, List, Optional
from ..models.task import Task


class TodoService:
    """
    Service class for managing tasks in the todo application.
    
    This class provides methods for all CRUD operations on tasks,
    including adding, deleting, updating, viewing, and marking
    tasks as complete/incomplete.
    """
    
    def __init__(self):
        """Initialize the TodoService with empty storage."""
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1
    
    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task to the todo list.
        
        Args:
            title: The title of the task (1-100 characters)
            description: Optional description of the task (up to 500 characters)
            
        Returns:
            The newly created Task object with auto-generated ID
            
        Raises:
            ValueError: If title or description don't meet length requirements
        """
        # Validate inputs before creating task
        if not (1 <= len(title) <= 100):
            raise ValueError("Title must be between 1 and 100 characters")
        if len(description) > 500:
            raise ValueError("Description must be 500 characters or less")
        
        # Create task with auto-generated ID
        task_id = self._next_id
        self._next_id += 1
        
        task = Task(
            id=task_id,
            title=title,
            description=description,
            status=False,  # New tasks are incomplete by default
            created_at=datetime.now()
        )
        
        # Store the task
        self._tasks[task_id] = task
        return task
    
    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by its ID.
        
        Args:
            task_id: The ID of the task to retrieve
            
        Returns:
            The Task object if found, None otherwise
        """
        return self._tasks.get(task_id)
    
    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks.
        
        Returns:
            A list of all Task objects, sorted by ID
        """
        return sorted(self._tasks.values(), key=lambda x: x.id)
    
    def update_task(self, task_id: int, title: Optional[str] = None, 
                   description: Optional[str] = None) -> Optional[Task]:
        """
        Update an existing task's title and/or description.
        
        Args:
            task_id: The ID of the task to update
            title: New title for the task (optional)
            description: New description for the task (optional)
            
        Returns:
            The updated Task object if successful, None if task doesn't exist
            
        Raises:
            ValueError: If new title or description don't meet length requirements
        """
        if task_id not in self._tasks:
            return None
        
        task = self._tasks[task_id]
        
        # Update title if provided
        if title is not None:
            if not (1 <= len(title) <= 100):
                raise ValueError("Title must be between 1 and 100 characters")
            task.title = title
        
        # Update description if provided
        if description is not None:
            if len(description) > 500:
                raise ValueError("Description must be 500 characters or less")
            task.description = description
        
        return task
    
    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.
        
        Args:
            task_id: The ID of the task to delete
            
        Returns:
            True if the task was successfully deleted, False if it didn't exist
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False
    
    def mark_complete(self, task_id: int) -> bool:
        """
        Mark a task as complete.
        
        Args:
            task_id: The ID of the task to mark as complete
            
        Returns:
            True if the task was successfully marked as complete, 
            False if the task didn't exist
        """
        if task_id in self._tasks:
            self._tasks[task_id].status = True
            return True
        return False
    
    def mark_incomplete(self, task_id: int) -> bool:
        """
        Mark a task as incomplete.
        
        Args:
            task_id: The ID of the task to mark as incomplete
            
        Returns:
            True if the task was successfully marked as incomplete, 
            False if the task didn't exist
        """
        if task_id in self._tasks:
            self._tasks[task_id].status = False
            return True
        return False