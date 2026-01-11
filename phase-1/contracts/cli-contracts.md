# CLI Command Contracts: Todo Console App

**Date**: 2026-01-11  
**Version**: 1.0

## Overview

This document defines the contract for all CLI commands in the Todo Console Application. It specifies the command format, parameters, expected responses, and error conditions.

## Command Format

The application accepts commands in the following general format:

```
command [arguments] [options]
```

## Available Commands

### 1. Add Task

#### Command
```
add "title" ["description"]
```

#### Parameters
- `title`: Required string (1-100 characters)
- `description`: Optional string (0-500 characters)

#### Example
```
add "Buy groceries" "Milk, eggs, bread"
```

#### Expected Response
```
Task #[ID] created: [title]
```

#### Error Conditions
- Title exceeds 100 characters: "Error: Title must be between 1 and 100 characters"
- Title is empty: "Error: Title cannot be empty"
- Description exceeds 500 characters: "Error: Description must be 500 characters or less"

### 2. Delete Task

#### Command
```
delete [ID]
```

#### Parameters
- `ID`: Required integer (positive)

#### Example
```
delete 1
```

#### Expected Response
```
Are you sure you want to delete task #[ID]? (y/n): 
```
After confirmation:
```
Task #[ID] deleted.
```

#### Error Conditions
- Invalid ID format: "Error: Task ID must be a positive integer"
- Task does not exist: "Error: Task #[ID] does not exist"

### 3. Update Task

#### Command
```
update [ID] [--title "new_title"] [--description "new_description"]
```

#### Parameters
- `ID`: Required integer (positive)
- `--title`: Optional string (1-100 characters)
- `--description`: Optional string (0-500 characters)

#### Example
```
update 1 --title "New title" --description "New description"
```

#### Expected Response
```
Task #[ID] updated.
```

#### Error Conditions
- Invalid ID format: "Error: Task ID must be a positive integer"
- Task does not exist: "Error: Task #[ID] does not exist"
- Title exceeds 100 characters: "Error: Title must be between 1 and 100 characters"
- Description exceeds 500 characters: "Error: Description must be 500 characters or less"

### 4. List Tasks

#### Command
```
list
```

#### Parameters
- None

#### Example
```
list
```

#### Expected Response
Table format:
```
ID | Status | Title            | Description
1  | ✓      | Buy groceries    | Milk, eggs, bread
2  | ○      | Call mom         | Schedule dentist appointment
```
Legend: ✓ = Complete, ○ = Incomplete

#### Error Conditions
- None (will show "No tasks found" if empty)

### 5. Mark Complete

#### Command
```
complete [ID]
```

#### Parameters
- `ID`: Required integer (positive)

#### Example
```
complete 1
```

#### Expected Response
```
Task #[ID] marked as complete.
```

#### Error Conditions
- Invalid ID format: "Error: Task ID must be a positive integer"
- Task does not exist: "Error: Task #[ID] does not exist"

### 6. Mark Incomplete

#### Command
```
incomplete [ID]
```

#### Parameters
- `ID`: Required integer (positive)

#### Example
```
incomplete 1
```

#### Expected Response
```
Task #[ID] marked as incomplete.
```

#### Error Conditions
- Invalid ID format: "Error: Task ID must be a positive integer"
- Task does not exist: "Error: Task #[ID] does not exist"

### 7. Help

#### Command
```
help
```

#### Parameters
- None

#### Example
```
help
```

#### Expected Response
```
Available commands:
  add "title" ["description"] - Add a new task
  delete [ID] - Delete a task
  update [ID] [--title "new_title"] [--description "new_description"] - Update a task
  list - List all tasks
  complete [ID] - Mark task as complete
  incomplete [ID] - Mark task as incomplete
  help - Show this help message
  exit - Exit the application
```

#### Error Conditions
- None

### 8. Exit

#### Command
```
exit
```

#### Parameters
- None

#### Example
```
exit
```

#### Expected Response
```
Goodbye!
```

#### Error Conditions
- None

## Common Error Responses

### Invalid Command
```
Error: Unknown command '[command]'. Use 'help' for available commands.
```

### Missing Arguments
```
Error: [command] requires [number] arguments but [provided] were given.
```

### General Error Format
```
Error: [descriptive error message]
```

## Validation Rules

1. All IDs must be positive integers
2. All titles must be between 1-100 characters
3. All descriptions must be between 0-500 characters
4. All string arguments containing spaces must be enclosed in quotes
5. Boolean status is represented as ✓ (complete) and ○ (incomplete)

## Response Format Consistency

- Success messages: "[Action] [entity] [result]"
- Error messages: "Error: [descriptive message]"
- Informational messages: Plain text without prefixes
- Confirmation prompts: "[question] (y/n): "