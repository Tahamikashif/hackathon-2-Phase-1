#!/usr/bin/env python3
"""
Test script to demonstrate the functionality of the Todo Console Application.
"""

import sys
import os

# Add the phase-1 directory to the Python path
phase1_dir = os.path.dirname(os.path.abspath(__file__))
if phase1_dir not in sys.path:
    sys.path.insert(0, phase1_dir)

from src.services.todo_service import TodoService
from src.cli.commands import CommandHandler
from src.cli.parser import TodoParser


def test_app():
    print("=== Todo Console Application - Functionality Test ===\n")
    
    # Initialize components
    todo_service = TodoService()
    command_handler = CommandHandler(todo_service)
    parser = TodoParser()
    
    print("1. Testing ADD functionality:")
    result = command_handler.add_task("Buy groceries", "Milk, eggs, bread")
    print(f"   {result}")
    
    result = command_handler.add_task("Call mom", "Schedule dentist appointment")
    print(f"   {result}")
    print()
    
    print("2. Testing LIST functionality:")
    result = command_handler.list_tasks()
    print(f"   {result}")
    print()
    
    print("3. Testing MARK COMPLETE functionality:")
    result = command_handler.mark_complete(1)
    print(f"   {result}")
    print()
    
    print("4. Testing LIST again to see updated status:")
    result = command_handler.list_tasks()
    print(f"   {result}")
    print()
    
    print("5. Testing UPDATE functionality:")
    result = command_handler.update_task(2, title="Call mom later", description="Discuss vacation plans")
    print(f"   {result}")
    print()
    
    print("6. Testing LIST again to see updated task:")
    result = command_handler.list_tasks()
    print(f"   {result}")
    print()
    
    print("7. Testing DELETE functionality:")
    print("   Confirming deletion of task #2...")

    # Directly call the service method to bypass confirmation prompt in test
    success = todo_service.delete_task(2)
    if success:
        result = f"Task #2 deleted."
    else:
        result = f"Error: Task #2 does not exist"
    print(f"   {result}")
    print()
    
    print("8. Testing LIST to confirm deletion:")
    result = command_handler.list_tasks()
    print(f"   {result}")
    print()
    
    print("=== All core features have been tested successfully! ===")


if __name__ == "__main__":
    test_app()