# AI Instructions for Todo Evolution System

This document provides context for AI assistants working on the Todo Evolution System project.

## Project Overview

The Todo Evolution System is a CLI-based todo application with 5 core features:
1. Add tasks with title and optional description
2. Delete tasks with confirmation
3. Update task title and/or description
4. View all tasks in a formatted list
5. Mark tasks as complete/incomplete

## Architecture

The application follows a layered architecture:
- **Models**: Data structures (Task model)
- **Services**: Business logic (TodoService)
- **CLI**: Command-line interface (parsers and command handlers)

## Code Standards

- Python 3.13+ required
- PEP 8 compliant code
- Type hints on all functions
- Functions limited to 50 lines or less
- 80%+ test coverage required
- No external dependencies (stdlib only for this phase)

## File Structure

```
phase-1/
├── src/
│   ├── main.py          # Main application entry point
│   ├── models/
│   │   └── task.py      # Task data model
│   ├── services/
│   │   └── todo_service.py  # Business logic
│   └── cli/
│       ├── commands.py   # Command handlers
│       └── parser.py     # Command parsing
├── tests/               # Test files
├── docs/                # Documentation
└── pyproject.toml       # Project configuration
```

## Implementation Notes

- Tasks are stored in-memory using a Python dictionary
- Task IDs are auto-generated as positive integers
- Input validation occurs at both the CLI and model levels
- The application provides user-friendly error messages
- Confirmation is required before deleting tasks

## Development Workflow

1. Follow the task breakdown in tasks.md
2. Implement features in priority order (P1 through P5)
3. Write tests before implementation (TDD approach)
4. Validate each user story independently before moving to the next
5. Maintain 80%+ test coverage throughout development

## Key Components

### Task Model
- Dataclass with validation in `__post_init__`
- Fields: id (int), title (str), description (str), status (bool), created_at (datetime)
- Title: 1-100 characters, Description: 0-500 characters

### TodoService
- Manages all task operations (CRUD + status toggling)
- In-memory storage with auto-incrementing IDs
- Returns appropriate values for each operation

### CLI Components
- Parser handles command interpretation
- Command handlers connect CLI to service layer
- Main loop manages user interaction and application flow

## Error Handling

- Invalid inputs are caught and reported with clear messages
- Non-existent task IDs are handled gracefully
- Title/description length validation is enforced
- Confirmation required for destructive operations (delete)