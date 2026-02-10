# Data Model: Todo App

**Date**: 2026-02-04
**Feature**: Todo App Features (001-todo-app)
**Status**: Complete

## Task Entity (Domain Model Component)

Based on the SP.PLAN architecture sketch, the Task entity serves as the core domain model component.

### Attributes

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| id | int | Yes | Sequential integer auto-generated starting from 1 | Unique identifier for the task |
| title | str | Yes | N/A | Short description of the task (max 200 characters) |
| description | str | No | Empty string | Detailed information about the task (max 1000 characters) |
| completed | bool | Yes | False | Completion status of the task |

### Validation Rules

1. **ID**: Must be a positive integer, auto-assigned sequentially starting from 1 (as per clarifications)
2. **Title**: Must be a non-empty string (length > 0 and <= 200 characters) (as per clarifications)
3. **Description**: Optional, can be an empty string (length <= 1000 characters) (as per clarifications)
4. **Completed**: Boolean value, defaults to False when creating a new task

### State Transitions

- `completed = False` → `completed = True` (when marking as complete via TodoService)
- `completed = True` → `completed = False` (when marking as incomplete via TodoService)

## TaskList Collection

### Structure

- **Type**: Dictionary mapping ID to Task objects
- **Format**: `{id: Task_object}`
- **Access**: O(1) lookup by ID
- **Storage**: In-memory only (as per constitution and SP.PLAN architecture sketch)

### Operations (Handled by TodoService)

1. **Add Task**: Insert new Task object with next available sequential ID
2. **Get Task**: Retrieve Task by ID with error handling for missing tasks
3. **Update Task**: Modify existing Task attributes (title/description/completion status) with validation
4. **Delete Task**: Remove Task by ID with error handling for missing tasks
5. **List All Tasks**: Retrieve all Task objects in insertion order

## Data Flow

### Creation (via TodoService)
1. User provides title and optional description through CLI
2. TodoService validates title is not empty and within length limits
3. TodoService assigns next available sequential ID
4. TodoService sets completed=False by default
5. TodoService stores Task object in in-memory collection

### Modification (via TodoService)
1. User provides task ID and new values through CLI
2. TodoService verifies task exists
3. TodoService updates specified attributes with validation
4. TodoService updates Task object in collection

### Retrieval (via TodoService)
1. User requests task(s) by ID or all tasks through CLI
2. TodoService retrieves requested task objects
3. TodoService returns tasks to CLI layer for presentation
4. CLI layer presents tasks in human-readable format to user

### Deletion (via TodoService)
1. User provides task ID through CLI
2. TodoService verifies task exists
3. TodoService removes task from in-memory collection
4. TodoService confirms deletion to CLI layer for user notification

## Constraints

1. No duplicate IDs allowed (enforced by sequential ID assignment)
2. Task titles must be non-empty and ≤ 200 characters (as per clarifications)
3. Task descriptions must be ≤ 1000 characters (as per clarifications)
4. Task objects must conform to attribute requirements
5. Memory usage must remain reasonable (target: < 2MB for 1000 tasks)
6. In-memory only storage - no persistence (as per constitution and SP.PLAN)

## Architecture Compliance

This data model aligns with the SP.PLAN architecture sketch:
- Serves as the Domain Model component
- Used by the Service Layer (TodoService) for business logic
- Accessed via the CLI Layer for user interaction
- Stored in-memory as required by constitution