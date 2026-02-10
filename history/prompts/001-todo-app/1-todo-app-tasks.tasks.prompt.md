---
id: 1
title: Todo App Tasks
stage: tasks
date: 2026-02-04
surface: agent
model: claude-opus-4-5-20251101
feature: 001-todo-app
branch: 001-todo-app
user: Aamir
command: /sp.tasks
labels: [tasks, implementation, planning]
links:
  spec: specs/001-todo-app/spec.md
  plan: specs/001-todo-app/plan.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/001-todo-app/tasks.md
tests:
 - none
---

## Prompt


## Response snapshot

# Implementation Tasks: Todo App Features

**Feature**: Todo App Features (001-todo-app)
**Generated**: 2026-02-04
**Spec Link**: [spec.md](./spec.md) | **Plan Link**: [plan.md](./plan.md)

## Implementation Strategy

Build the application incrementally, following the SP.PLAN architecture. Implement the Domain Model first (Task entity), then Service Layer (TodoService), and finally CLI Layer. Each user story should be independently testable, starting with the foundational Add Task functionality (User Story 1) as the MVP.

---

## Phase 1: Setup & Project Structure

**Goal**: Establish project foundation with required directory structure and configuration.

- [ ] T001 Create project structure per implementation plan: `src/models/`, `src/services/`, `src/cli/`
- [ ] T002 Initialize project root with proper Python package structure (`__init__.py` files)

---

## Phase 2: Foundational Components

**Goal**: Build the foundational components that all user stories depend on.

- [ ] T003 [P] Create Task model in `src/models/task.py` with id, title, description, completed attributes
- [ ] T004 [P] Implement Task validation logic with title/description length checks per clarifications
- [ ] T005 Create TodoService in `src/services/todo_service.py` with in-memory storage
- [ ] T006 Implement sequential ID generation starting from 1
- [ ] T007 [P] Add error handling with user-friendly messages (no technical details)

---

## Phase 3: User Story 1 - Add New Tasks (Priority: P1)

**Goal**: Implement the foundational functionality to add tasks with auto-generated IDs and default incomplete status.

**Independent Test**: Can be fully tested by adding a task and verifying it appears in the task list with a unique ID and incomplete status.

- [ ] T008 [P] [US1] Implement add_task method in TodoService with validation
- [ ] T009 [P] [US1] Handle empty title validation per FR-010 (reject new tasks with empty titles)
- [ ] T010 [P] [US1] Handle title length validation per FR-011 (max 200 characters)
- [ ] T011 [P] [US1] Handle description length validation per FR-012 (max 1000 characters)
- [ ] T012 [US1] Create CLI add command in `src/cli/main.py`
- [ ] T013 [US1] Test adding tasks with various inputs (valid titles, optional descriptions)

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Implement functionality to display all tasks with ID, title, and completion status.

**Independent Test**: Can be fully tested by viewing the list of tasks and verifying all existing tasks are displayed with correct ID, title, and status.

- [ ] T014 [P] [US2] Implement get_all_tasks method in TodoService
- [ ] T015 [P] [US2] Format task display with ID, title, and completion status
- [ ] T016 [US2] Create CLI list command in `src/cli/main.py`
- [ ] T017 [US2] Test displaying various task states (completed/incomplete, with/without descriptions)

---

## Phase 5: User Story 3 - Mark Tasks Complete/Incomplete (Priority: P2)

**Goal**: Implement functionality to toggle task completion status by ID.

**Independent Test**: Can be fully tested by toggling a task's status and verifying the change is reflected when viewing tasks.

- [ ] T018 [P] [US3] Implement mark_task_completed method in TodoService
- [ ] T019 [P] [US3] Add ID validation per FR-009 (ensure task exists before operation)
- [ ] T020 [US3] Create CLI complete/incomplete commands in `src/cli/main.py`
- [ ] T021 [US3] Test toggling task status both ways (complete↔incomplete)

---

## Phase 6: User Story 4 - Update Task Details (Priority: P3)

**Goal**: Implement functionality to modify title or description of existing tasks by ID.

**Independent Test**: Can be fully tested by updating a task's details and verifying the changes persist when viewing the task list.

- [ ] T022 [P] [US4] Implement update_task method in TodoService
- [ ] T023 [P] [US4] Add ID validation per FR-009 (ensure task exists before operation)
- [ ] T024 [P] [US4] Handle title length validation per FR-011 during updates
- [ ] T025 [US4] Create CLI update command in `src/cli/main.py`
- [ ] T026 [US4] Test updating title and description separately

---

## Phase 7: User Story 5 - Delete Tasks (Priority: P3)

**Goal**: Implement functionality to remove tasks by ID.

**Independent Test**: Can be fully tested by deleting a task and verifying it no longer appears in the task list.

- [ ] T027 [P] [US5] Implement delete_task method in TodoService
- [ ] T028 [P] [US5] Add ID validation per FR-009 (ensure task exists before operation)
- [ ] T029 [US5] Create CLI delete command in `src/cli/main.py`
- [ ] T030 [US5] Test deleting tasks and verifying they disappear from list

---

## Phase 8: Edge Case Handling

**Goal**: Implement proper error handling for edge cases identified in the specification.

- [ ] T031 [P] Handle missing task errors (update/delete/get operations)
- [ ] T032 [P] Handle invalid task ID errors (non-existent IDs)
- [ ] T033 [P] Validate empty title for new tasks with user-friendly error messages
- [ ] T034 [P] Improve error message clarity per SC-005 (indicate what went wrong and how to correct)

---

## Phase 9: CLI Interface Enhancement

**Goal**: Enhance the CLI to support interactive mode and all required operations.

- [ ] T035 Create main application entry point in `src/cli/main.py`
- [ ] T036 Implement interactive menu mode for user-friendly interaction
- [ ] T037 Add command-line argument parsing for non-interactive use
- [ ] T038 [P] Format all output to be human-readable per FR-008
- [ ] T039 [P] Ensure clear status indicators for completed/incomplete tasks

---

## Phase 10: Polish & Integration

**Goal**: Integrate all components and perform final validation.

- [ ] T040 Integrate all components: Task → TodoService → CLI
- [ ] T041 Test complete user workflows (add, view, update, delete, mark complete)
- [ ] T042 Validate all functional requirements (FR-001 through FR-012)
- [ ] T043 Verify success criteria (SC-001 through SC-005)
- [ ] T044 Final testing with 100+ tasks to validate performance criteria

---

## Dependencies

**User Story Completion Order**:
1. User Story 1 (Add Tasks) - Foundation
2. User Story 2 (View Tasks) - Requires User Story 1
3. User Story 3 (Mark Complete/Incomplete) - Independent after User Story 1
4. User Story 4 (Update Task) - Independent after User Story 1
5. User Story 5 (Delete Task) - Independent after User Story 1

**Parallel Execution Opportunities**:
- Tasks T008-T011 (US1) can be developed in parallel with T014-T015 (US2)
- Tasks T018-T020 (US3), T022-T024 (US4), and T027-T028 (US5) can be developed in parallel after foundational components are complete
- All CLI command implementations can be developed in parallel after service methods are ready

---

## MVP Scope

The MVP includes User Story 1 (Add Tasks) and User Story 2 (View Tasks) functionality:
- Task creation with validation
- Display of all tasks
- Basic CLI interaction
- In-memory storage

## Outcome

- ✅ Impact: Created comprehensive task breakdown for todo app implementation
- 🧪 Tests: none
- 📁 Files: specs/001-todo-app/tasks.md
- 🔁 Next prompts: Begin implementation with /sp.implement
- 🧠 Reflection: Tasks organized by user story and priority, enabling independent development

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS - All tasks follow checklist format with proper IDs, story labels, and file paths
- Prompt variant (if applicable): standard task generation
- Next experiment (smallest change to try): Begin implementation of foundational components