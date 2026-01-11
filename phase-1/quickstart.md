# Quickstart Guide: Phase I - In-Memory Python Console Todo App

**Date**: 2026-01-11  
**Version**: 1.0

## Overview

This guide provides step-by-step instructions to quickly set up and run the CLI-based todo application with 5 core features: Add, Delete, Update, View, and Mark Complete/Incomplete tasks.

## Prerequisites

- Python 3.13 or higher
- UV package manager
- Git (for cloning/downloading the repository)

## Setup Instructions

### 1. Clone or Download the Repository

```bash
git clone <repository-url>
cd <repository-directory>
cd phase-1
```

### 2. Install Dependencies

```bash
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
uv pip install -r requirements.txt
```

If no requirements.txt exists yet, create one with:

```bash
echo "# No external dependencies required for this phase" > requirements.txt
```

### 3. Run the Application

```bash
cd src
python main.py
```

## Usage Guide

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

## Troubleshooting

### Common Issues

1. **Command not recognized**
   - Make sure you're using the correct command syntax
   - Use `help` to see all available commands

2. **Invalid task ID**
   - Verify the task ID exists in the list
   - Use `list` to see all current tasks

3. **Title/description length errors**
   - Titles must be 1-100 characters
   - Descriptions must be 0-500 characters

## Development Setup

For contributors who want to modify the application:

1. Set up the virtual environment as described above
2. Install additional development dependencies:
   ```bash
   uv pip install pytest pytest-cov ruff mypy
   ```
3. Run tests:
   ```bash
   pytest tests/
   ```
4. Check code quality:
   ```bash
   ruff check src/
   mypy src/
   ```

## Next Steps

- Explore the source code in the `src/` directory
- Look at tests in the `tests/` directory
- Review the documentation in the `docs/` directory