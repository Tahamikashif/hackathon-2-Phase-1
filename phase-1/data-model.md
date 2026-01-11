# Data Model: Phase I - In-Memory Python Console Todo App

**Date**: 2026-01-11  
**Feature**: CLI Todo Application  
**Status**: Defined

## Overview

This document defines the data model for the CLI-based todo application. It specifies the structure, relationships, and constraints for the core entities used in the system.

## Core Entity: Task

### Definition

The `Task` entity represents a single todo item in the system.

### Attributes

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | int | Auto-generated, Unique, Positive | Unique identifier for the task |
| title | str | 1-100 characters | Brief description of the task |
| description | str | 0-500 characters | Detailed information about the task (optional) |
| status | bool | True/False | Completion status (True = complete, False = incomplete) |
| created_at | datetime | UTC timestamp | Time when the task was created |

### Data Class Implementation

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
        if not isinstance(self.id, int) or self.id <= 0:
            raise ValueError("ID must be a positive integer")
```

### Validation Rules

1. **ID Validation**: Must be a positive integer, auto-assigned by the system
2. **Title Validation**: Must be between 1 and 100 characters (inclusive)
3. **Description Validation**: Must be between 0 and 500 characters (inclusive)
4. **Status Validation**: Must be a boolean value (True/False)
5. **Timestamp Validation**: Must be a valid datetime object

### State Transitions

Tasks can transition between two states:
- **Incomplete** (status = False) → **Complete** (status = True): When marked as complete
- **Complete** (status = True) → **Incomplete** (status = False): When marked as incomplete

### Relationships

The `Task` entity is independent and does not have explicit relationships with other entities in this phase. Future phases may introduce categories, tags, or priority levels that would create relationships.

## Storage Model

### In-Memory Storage

Tasks are stored in-memory using a Python dictionary:

```python
# Internal storage structure
tasks: Dict[int, Task] = {}
next_id: int = 1  # Counter for generating unique IDs
```

### Operations

1. **Create**: Add a new Task to the dictionary with a unique ID
2. **Read**: Retrieve a Task by its ID from the dictionary
3. **Update**: Modify an existing Task in the dictionary
4. **Delete**: Remove a Task from the dictionary by its ID
5. **List**: Iterate through all Tasks in the dictionary

## Serialization

Tasks are serialized for display purposes as follows:
- ID and status are always shown
- Title is displayed as-is
- Description is truncated if too long for display
- Timestamp is formatted as "YYYY-MM-DD HH:MM:SS"

## Constraints

1. **Uniqueness**: Each Task must have a unique ID
2. **Immutability**: Once created, a Task's ID cannot be changed
3. **Integrity**: Task attributes must pass validation before being stored
4. **Consistency**: Status updates must be reflected consistently across the system

## Error Handling

Invalid data attempts will result in appropriate error messages:
- Invalid title length → "Title must be between 1 and 100 characters"
- Invalid description length → "Description must be 500 characters or less"
- Invalid ID → "ID must be a positive integer"