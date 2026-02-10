# Quickstart Guide: Todo App

**Date**: 2026-02-04
**Feature**: Todo App Features (001-todo-app)

## Prerequisites

- Python 3.13 or higher
- No external dependencies required (uses only standard library as per constitution)

## Setup

1. Clone or download the repository
2. Navigate to the project directory
3. Run the application: `python -m src.cli.main`

## Architecture Overview

Based on the SP.PLAN architecture sketch:
- **Domain Model**: `src/models/task.py` - Task entity representing a single todo item
- **Service Layer**: `src/services/todo_service.py` - Contains business logic for task operations
- **CLI Layer**: `src/cli/main.py` - Handles user input/output and delegates to services
- **Data Flow**: User Input → CLI → Service Layer → In-Memory Storage → CLI Output

## Usage

### Interactive Mode
Run without arguments to enter interactive menu:
```bash
python -m src.cli.main
```

### Command Line Mode
Use command-line arguments for specific operations:

**Add a new task:**
```bash
python -m src.cli.main add "Task title" "Optional description"
```
*(Task ID is auto-generated as a sequential integer starting from 1)*

**View all tasks:**
```bash
python -m src.cli.main list
```

**Update a task:**
```bash
python -m src.cli.main update <task_id> "New title" "New description"
```
*(Title max length: 200 characters, Description max length: 1000 characters)*

**Delete a task:**
```bash
python -m src.cli.main delete <task_id>
```

**Mark task as complete:**
```bash
python -m src.cli.main complete <task_id>
```

**Mark task as incomplete:**
```bash
python -m src.cli.main incomplete <task_id>
```

## Example Workflow

1. Start the interactive mode: `python -m src.cli.main`
2. Add tasks using the "Add Task" option (titles must be 1-200 characters, non-empty)
3. View tasks using the "View Tasks" option
4. Mark tasks as complete when done
5. Update or delete tasks as needed
6. Exit when finished

## Troubleshooting

- If getting import errors, ensure you're running from the project root directory
- Task IDs must be integers that exist in the current task list
- Titles cannot be empty when creating new tasks and must be ≤ 200 characters
- Descriptions must be ≤ 1000 characters
- All error messages are user-friendly without technical details (as per clarifications)