"""
CLI parser for the todo application.

This module implements the CLI parser that interprets user commands
and extracts relevant arguments.
"""
import argparse
import shlex
from typing import List, Optional, Tuple, Dict, Any


class TodoParser:
    """
    Parser for the todo application CLI commands.
    
    This class parses user input commands and returns structured data
    that can be processed by the command handlers.
    """
    
    def __init__(self):
        """Initialize the TodoParser."""
        self.parser = argparse.ArgumentParser(
            prog='TodoApp',
            description='CLI-based todo application'
        )
        
        # Create subparsers for different commands
        self.subparsers = self.parser.add_subparsers(dest='command')
        
        # Add command
        add_parser = self.subparsers.add_parser('add', help='Add a new task')
        add_parser.add_argument('title', help='Task title (1-100 characters)')
        add_parser.add_argument('description', nargs='?', default='', 
                               help='Task description (0-500 characters)')
        
        # List command
        self.subparsers.add_parser('list', help='List all tasks')
        
        # Update command
        update_parser = self.subparsers.add_parser('update', help='Update a task')
        update_parser.add_argument('task_id', type=int, help='Task ID to update')
        update_parser.add_argument('--title', help='New title for the task')
        update_parser.add_argument('--description', help='New description for the task')
        
        # Delete command
        delete_parser = self.subparsers.add_parser('delete', help='Delete a task')
        delete_parser.add_argument('task_id', type=int, help='Task ID to delete')
        
        # Complete command
        complete_parser = self.subparsers.add_parser('complete', help='Mark task as complete')
        complete_parser.add_argument('task_id', type=int, help='Task ID to mark complete')
        
        # Incomplete command
        incomplete_parser = self.subparsers.add_parser('incomplete', help='Mark task as incomplete')
        incomplete_parser.add_argument('task_id', type=int, help='Task ID to mark incomplete')
        
        # Help command
        self.subparsers.add_parser('help', help='Show help information')
        
        # Exit command
        self.subparsers.add_parser('exit', help='Exit the application')
    
    def parse_command(self, user_input: str) -> Dict[str, Any]:
        """
        Parse user input command and return structured data.

        Args:
            user_input: Raw user input string

        Returns:
            A dictionary containing parsed command information
        """
        try:
            # Split the input into tokens, respecting quotes
            tokens = shlex.split(user_input)

            # Handle special cases that argparse doesn't handle well
            if len(tokens) > 0:
                command = tokens[0].lower()

                if command == 'help':
                    return {'command': 'help'}

                if command == 'exit':
                    return {'command': 'exit'}

                # For the add command, we need to handle quoted strings specially
                if command == 'add':
                    return self._parse_add_command(user_input)

            # For other commands, use argparse
            args = self.parser.parse_args(tokens)

            # Convert argparse namespace to dictionary
            result = vars(args)
            return result
        except SystemExit:
            # argparse calls sys.exit on error, we need to catch this
            # and return an error indication instead
            return {'command': None, 'error': 'Invalid command syntax'}
        except Exception as e:
            return {'command': None, 'error': str(e)}
    
    def _parse_add_command(self, user_input: str) -> Dict[str, Any]:
        """
        Special handling for the 'add' command to properly parse quoted strings.
        
        Args:
            user_input: Raw user input string for add command
            
        Returns:
            A dictionary containing parsed command information
        """
        try:
            # Split the command from the arguments
            parts = user_input.split(' ', 1)
            if len(parts) < 2:
                return {'command': 'add', 'error': 'Missing title for add command'}
            
            # Use shlex to properly handle quoted strings
            args_parts = shlex.split(parts[1])
            
            if len(args_parts) == 0:
                return {'command': 'add', 'error': 'Missing title for add command'}
            
            title = args_parts[0]
            description = args_parts[1] if len(args_parts) > 1 else ""
            
            return {
                'command': 'add',
                'title': title,
                'description': description
            }
        except Exception as e:
            return {'command': 'add', 'error': f'Error parsing add command: {str(e)}'}
    
    def validate_task_id(self, task_id: int) -> bool:
        """
        Validate that a task ID is a positive integer.
        
        Args:
            task_id: The task ID to validate
            
        Returns:
            True if the task ID is valid, False otherwise
        """
        return isinstance(task_id, int) and task_id > 0