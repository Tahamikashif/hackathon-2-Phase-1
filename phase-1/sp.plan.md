# Implementation Plan: Phase I - In-Memory Python Console Todo App

**Branch**: `1-basic-todo` | **Date**: 2026-01-11 | **Spec**: [link]
**Input**: Feature specification from `/specs/phase-1-basic-todo/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Build a CLI-based todo application with 5 core features: Add, Delete, Update, View, and Mark Complete/Incomplete tasks. The application will use in-memory storage and follow Python best practices with PEP 8 compliance, type hints, and 80%+ test coverage.

## Technical Context

**Language/Version**: Python 3.13
**Primary Dependencies**: None initially (stdlib only), possibly argparse for CLI parsing
**Storage**: In-memory (Python dict/list)
**Testing**: pytest
**Target Platform**: Cross-platform CLI application
**Project Type**: Single console application
**Performance Goals**: Sub-second response times for all operations
**Constraints**: <50ms p95 for all operations, <100MB memory usage, no external dependencies
**Scale/Scope**: Up to 10,000 tasks in memory

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- ✅ Spec-Driven: Based on feature spec in `/specs/phase-1-basic-todo/spec.md`
- ✅ AI-First: All code will be generated via Claude Code
- ✅ Clean Code: PEP 8 compliant, type hints on all functions, <50 lines per function
- ✅ 80%+ test coverage: Testing plan included in development workflow
- ✅ Phase Isolation: Contained within phase-1 directory
- ✅ Python 3.13+ only: Confirmed in technical context
- ✅ UV package manager: Will use for dependency management
- ✅ Process documented: All prompts and iterations will be documented

## Project Structure

### Documentation (this feature)

```text
specs/phase-1-basic-todo/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
# Option 1: Single project (DEFAULT)
phase-1/src/
├── main.py
├── models/
│   └── task.py
├── services/
│   └── todo_service.py
└── cli/
    ├── commands.py
    └── parser.py

phase-1/tests/
├── unit/
│   ├── test_models/
│   ├── test_services/
│   └── test_cli/
└── integration/
    └── test_end_to_end.py

phase-1/docs/
├── prompts.md
├── iterations.md
└── claude.md
```

**Structure Decision**: Selected single project structure with models, services, and CLI components separated for maintainability.

## Phase 0: Research & Unknown Resolution

### Research Tasks

1. **Python CLI Framework Decision**:
   - Task: "Research CLI frameworks for Python (argparse, click, typer) for console todo app"
   - Decision: Using argparse (stdlib) to minimize dependencies
   - Rationale: Part of stdlib, sufficient for this simple CLI application
   - Alternatives considered: Click (more features, extra dependency), Typer (modern, extra dependency)

2. **Data Storage Approach**:
   - Task: "Research in-memory storage options for Python (dict vs list vs dataclass) for todo app"
   - Decision: Using dictionary with auto-incrementing integer keys
   - Rationale: Provides O(1) lookup by ID, easy to implement, fits requirements
   - Alternatives considered: List (would require search), dataclass storage (unnecessarily complex)

3. **Task Representation**:
   - Task: "Research best practices for representing task objects in Python (class vs dict vs named tuple)"
   - Decision: Using dataclass with type hints
   - Rationale: Clean, immutable by design, type-hint friendly, Pythonic
   - Alternatives considered: Regular class, dict, named tuple

## Phase 1: Design & Contracts

### Data Model (`data-model.md`)

```python
from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Task:
    id: int
    title: str
    description: str
    status: bool  # True for complete, False for incomplete
    created_at: datetime
    
    def __post_init__(self):
        # Validation
        if not (1 <= len(self.title) <= 100):
            raise ValueError("Title must be between 1 and 100 characters")
        if len(self.description) > 500:
            raise ValueError("Description must be 500 characters or less")
```

### API Contracts

#### CLI Commands
- `add "title" "optional description"` - Add a new task
- `delete <id>` - Delete a task with confirmation
- `update <id> --title "new title" --description "new description"` - Update task
- `list` - Show all tasks in tabular format
- `complete <id>` - Mark task as complete
- `incomplete <id>` - Mark task as incomplete
- `help` - Show help information
- `exit` - Quit the application

#### Expected Output Format
Tasks displayed in table format:
```
ID | Status | Title | Description
1  | ✓      | Buy groceries | Milk, eggs, bread
2  | ○      | Call mom      | Schedule dentist appointment
```

## Phase 2: Development Tasks

**Note**: Detailed tasks will be generated in `tasks.md` using `/sp.tasks`

### High-Level Implementation Steps
1. Create Task model with validation
2. Implement TodoService with all required operations
3. Build CLI parser to handle commands
4. Create command handlers to connect CLI to service
5. Implement main application loop
6. Write comprehensive tests
7. Perform quality assurance (linting, type checking)
8. Create documentation

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| (None) | (None) | (None) |

**Version**: 1.0.0 | **Date**: 2026-01-11