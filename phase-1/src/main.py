"""
Main entry point for the Todo Console Application.

This module implements the main application loop that handles
user input and coordinates the various components of the todo app.
"""
import sys
import os

# Add the phase-1 directory to the Python path so imports work correctly
current_dir = os.path.dirname(os.path.abspath(__file__))  # This is phase-1/src/
parent_dir = os.path.dirname(current_dir)  # This is phase-1/
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

from src.services.todo_service import TodoService
from src.cli.commands import CommandHandler
from src.cli.parser import TodoParser


def main():
    """
    Main entry point for the Todo Console Application.
    
    This function initializes all components and starts the
    main application loop that handles user commands.
    """
    print("Welcome to the Todo Console Application!")
    print("Type 'help' for available commands or 'exit' to quit.\n")
    
    # Initialize the application components
    todo_service = TodoService()
    command_handler = CommandHandler(todo_service)
    parser = TodoParser()
    
    # Main application loop
    while True:
        try:
            # Display prompt and get user input
            user_input = input("Todo App > ").strip()
            
            # Handle empty input
            if not user_input:
                continue
            
            # Parse the command
            parsed_command = parser.parse_command(user_input)
            
            # Handle parse errors
            if 'error' in parsed_command:
                print(f"Error: {parsed_command['error']}")
                continue
            
            command = parsed_command.get('command')
            
            # Process the command
            result = None
            if command == 'add':
                title = parsed_command.get('title', '')
                description = parsed_command.get('description', '')
                result = command_handler.add_task(title, description)
            
            elif command == 'list':
                result = command_handler.list_tasks()
            
            elif command == 'update':
                task_id = parsed_command.get('task_id')
                title = parsed_command.get('title')
                description = parsed_command.get('description')
                result = command_handler.update_task(task_id, title, description)
            
            elif command == 'delete':
                task_id = parsed_command.get('task_id')
                # Confirm deletion before proceeding
                task = todo_service.get_task(task_id)
                if task:
                    confirm = input(f"Are you sure you want to delete task #{task_id} '{task.title}'? (y/n): ")
                    if confirm.lower() in ['y', 'yes']:
                        result = command_handler.delete_task(task_id)
                    else:
                        result = "Deletion cancelled."
                else:
                    result = f"Error: Task #{task_id} does not exist"
            
            elif command == 'complete':
                task_id = parsed_command.get('task_id')
                result = command_handler.mark_complete(task_id)
            
            elif command == 'incomplete':
                task_id = parsed_command.get('task_id')
                result = command_handler.mark_incomplete(task_id)
            
            elif command == 'help':
                result = command_handler.show_help()
            
            elif command == 'exit':
                print("Goodbye!")
                break
            
            else:
                result = f"Error: Unknown command '{user_input.split()[0] if user_input.split() else ''}'. Use 'help' for available commands."
            
            # Display the result
            if result:
                print(result)
            print()  # Add a blank line for readability
            
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except EOFError:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            print("Please try again or contact support if the problem persists.\n")


if __name__ == "__main__":
    main()