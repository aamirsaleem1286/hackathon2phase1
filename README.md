# Todo App

A simple in-memory CLI-based todo application built with Python that supports the core CRUD operations.

## Features

- Add tasks with auto-generated IDs
- View all tasks
- Update task details
- Delete tasks
- Toggle task completion status
- In-memory storage (no persistence)

## Prerequisites

- Python 3.13 or higher

## Installation

1. Clone or download the repository
2. Navigate to the project directory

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

**View all tasks:**
```bash
python -m src.cli.main list
```

**Update a task:**
```bash
python -m src.cli.main update <task_id> "New title" "New description"
```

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

## Architecture

This application follows the SP.PLAN architecture with clean separation of concerns:

- **Domain Model**: `src/models/task.py` - Task entity representing a single todo item
- **Service Layer**: `src/services/todo_service.py` - Contains business logic for task operations
- **CLI Layer**: `src/cli/main.py` - Handles user input/output and delegates to services
- **Data Flow**: User Input → CLI → Service Layer → In-Memory Storage → CLI Output

## Constraints

- In-memory only storage (no file I/O)
- CLI interface only
- No external dependencies beyond Python standard library
- Task titles must be 1-200 characters
- Task descriptions must be ≤ 1000 characters
- Sequential integer IDs starting from 1

## Example Workflow

1. Start the interactive mode: `python -m src.cli.main`
2. Add tasks using the "add" command
3. View tasks using the "list" command
4. Mark tasks as complete when done
5. Update or delete tasks as needed
6. Exit when finished

## Troubleshooting

- If getting import errors, ensure you're running from the project root directory
- Task IDs must be integers that exist in the current task list
- Titles cannot be empty when creating new tasks and must be ≤ 200 characters
- All error messages are user-friendly without technical details