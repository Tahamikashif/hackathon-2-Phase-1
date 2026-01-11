"""
CLI command handlers for the todo application.

This module implements the CLI command handlers that connect
user commands to the TodoService.
"""
from typing import Optional
from ..services.todo_service import TodoService


class CommandHandler:
    """
    Handles CLI commands for the todo application.
    
    This class processes user commands and interacts with the TodoService
    to perform the requested operations.
    """
    
    def __init__(self, todo_service: TodoService):
        """
        Initialize the CommandHandler with a TodoService instance.
        
        Args:
            todo_service: The TodoService to use for task operations
        """
        self.todo_service = todo_service
    
    def add_task(self, title: str, description: str = "") -> str:
        """
        Handle the 'add' command to create a new task.
        
        Args:
            title: The title of the task to add
            description: Optional description of the task
            
        Returns:
            A string message indicating the result of the operation
        """
        try:
            task = self.todo_service.add_task(title, description)
            return f"Task #{task.id} created: {task.title}"
        except ValueError as e:
            return f"Error: {str(e)}"
    
    def list_tasks(self) -> str:
        """
        Handle the 'list' command to display all tasks.
        
        Returns:
            A formatted string showing all tasks in a table format
        """
        tasks = self.todo_service.get_all_tasks()
        
        if not tasks:
            return "No tasks found."
        
        # Create table header
        result = f"{'ID':<3} | {'Status':<6} | {'Title':<20} | {'Description'}\n"
        result += "-" * 60 + "\n"
        
        # Add each task to the table
        for task in tasks:
            status = "C" if task.status else "I"  # Use "C" for complete, "I" for incomplete
            title = task.title[:18] + ".." if len(task.title) > 20 else task.title
            description = task.description[:30] + ".." if len(task.description) > 30 else task.description
            result += f"{task.id:<3} | {status:<6} | {title:<20} | {description}\n"
        
        return result
    
    def update_task(self, task_id: int, title: Optional[str] = None, 
                   description: Optional[str] = None) -> str:
        """
        Handle the 'update' command to modify an existing task.
        
        Args:
            task_id: The ID of the task to update
            title: New title for the task (optional)
            description: New description for the task (optional)
            
        Returns:
            A string message indicating the result of the operation
        """
        try:
            task = self.todo_service.update_task(task_id, title, description)
            if task:
                return f"Task #{task.id} updated."
            else:
                return f"Error: Task #{task_id} does not exist"
        except ValueError as e:
            return f"Error: {str(e)}"
    
    def delete_task(self, task_id: int) -> str:
        """
        Handle the 'delete' command to remove a task.
        
        Args:
            task_id: The ID of the task to delete
            
        Returns:
            A string message indicating the result of the operation
        """
        success = self.todo_service.delete_task(task_id)
        if success:
            return f"Task #{task_id} deleted."
        else:
            return f"Error: Task #{task_id} does not exist"
    
    def mark_complete(self, task_id: int) -> str:
        """
        Handle the 'complete' command to mark a task as complete.
        
        Args:
            task_id: The ID of the task to mark as complete
            
        Returns:
            A string message indicating the result of the operation
        """
        success = self.todo_service.mark_complete(task_id)
        if success:
            return f"Task #{task_id} marked as complete."
        else:
            return f"Error: Task #{task_id} does not exist"
    
    def mark_incomplete(self, task_id: int) -> str:
        """
        Handle the 'incomplete' command to mark a task as incomplete.
        
        Args:
            task_id: The ID of the task to mark as incomplete
            
        Returns:
            A string message indicating the result of the operation
        """
        success = self.todo_service.mark_incomplete(task_id)
        if success:
            return f"Task #{task_id} marked as incomplete."
        else:
            return f"Error: Task #{task_id} does not exist"
    
    def show_help(self) -> str:
        """
        Handle the 'help' command to display available commands.
        
        Returns:
            A formatted string showing all available commands
        """
        help_text = """
Available commands:
  add "title" ["description"] - Add a new task
  delete [ID] - Delete a task
  update [ID] [--title "new_title"] [--description "new_description"] - Update a task
  list - List all tasks
  complete [ID] - Mark task as complete
  incomplete [ID] - Mark task as incomplete
  help - Show this help message
  exit - Exit the application
        """.strip()
        return help_text