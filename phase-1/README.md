# Todo Evolution System - Phase I

CLI-based todo application with 5 core features: Add, Delete, Update, View, and Mark Complete/Incomplete tasks.

## Features

1. **Add Task** - Input: title (1-100 chars), description (0-500 chars) - Output: Task created with auto-generated ID
2. **Delete Task** - Input: Task ID - Output: Task removed after confirmation
3. **Update Task** - Input: Task ID, new title and/or description - Output: Task updated
4. **View Tasks** - Input: None - Output: List all tasks with ID, status (✓/○), title, description
5. **Mark Complete/Incomplete** - Input: Task ID - Output: Toggle task status

## Setup

1. Ensure you have Python 3.13+ installed
2. Clone the repository
3. Navigate to the `phase-1` directory
4. Install dependencies: `uv pip install -r requirements.txt` (or use the pyproject.toml)
5. Run the application: `python src/main.py`

## Usage

Once the application is running, you'll see a prompt like:

```
Todo App > 
```

### Available Commands

#### Add a Task
```
Todo App > add "Buy groceries" "Milk, eggs, bread"
```
- Creates a new task with the given title and description
- Title must be 1-100 characters
- Description is optional (0-500 characters)

#### View All Tasks
```
Todo App > list
```
- Displays all tasks in a table format
- Shows ID, Status (✓/○), Title, and Description

#### Update a Task
```
Todo App > update 1 --title "New title" --description "New description"
```
- Updates the title and/or description of the task with the given ID
- Either title or description can be updated individually

#### Mark Complete
```
Todo App > complete 1
```
- Marks the task with the given ID as complete (✓)

#### Mark Incomplete
```
Todo App > incomplete 1
```
- Marks the task with the given ID as incomplete (○)

#### Delete a Task
```
Todo App > delete 1
```
- Prompts for confirmation before deleting the task with the given ID

#### Help
```
Todo App > help
```
- Shows a list of all available commands

#### Exit
```
Todo App > exit
```
- Exits the application

## Example Session

```
Todo App > add "Buy groceries" "Milk, eggs, bread"
Task #1 created: Buy groceries
Todo App > add "Call mom" "Schedule dentist appointment"
Task #2 created: Call mom
Todo App > list
ID | Status | Title            | Description
1  | ○      | Buy groceries    | Milk, eggs, bread
2  | ○      | Call mom         | Schedule dentist appointment
Todo App > complete 1
Task #1 marked as complete
Todo App > list
ID | Status | Title            | Description
1  | ✓      | Buy groceries    | Milk, eggs, bread
2  | ○      | Call mom         | Schedule dentist appointment
Todo App > exit
Goodbye!
```

## Technical Details

- Language: Python 3.13+
- Architecture: Layered (Models, Services, CLI)
- Storage: In-memory (Python dict)
- Validation: At both input and model level
- Dependencies: Standard library only (no external dependencies in this phase)

## Quality Standards

- PEP 8 compliant
- Type hints on all functions
- 80%+ test coverage
- Max 50 lines per function
- All acceptance criteria met