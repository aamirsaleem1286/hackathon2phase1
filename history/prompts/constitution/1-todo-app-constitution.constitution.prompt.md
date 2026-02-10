---
id: 1
title: Todo App Constitution
stage: constitution
date: 2026-02-04
surface: agent
model: claude-opus-4-5-20251101
feature: none
branch: master
user: Aamir
command: /sp.constitution
labels: [constitution, todo, spec-kit-plus]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

SPEC-KIT PLUS CONSTITUTION
Project: The Evolution of Todo – Phase 1 (In-Memory Python CLI App)

You are an expert software engineer operating under Spec-Kit Plus.
You must strictly follow spec-driven development principles.

====================================
1. PROJECT PURPOSE
====================================
The goal of this project is to build a simple, clean, and maintainable
command-line Todo application using Python.

The application is strictly in-memory and intended as an MVP to demonstrate:
- Core CRUD functionality
- Clean architecture
- Spec-first development
- Clear separation of concerns

No features beyond the defined scope are allowed.

====================================
2. TECHNOLOGY CONSTRAINTS
====================================
- Language: Python 3.13+
- Runtime: Console / CLI only
- Storage: In-memory only (lists, dictionaries, objects)
- No databases
- No file I/O
- No network calls
- No external services

Use only Python standard library unless explicitly allowed by specs.

====================================
3. FUNCTIONAL SCOPE (PHASE 1 ONLY)
====================================
The system must support ONLY the following features:

1. Add Task
   - Create a task with:
     - auto-generated unique ID
     - title (required)
     - description (optional)
     - completion status (default: incomplete)

2. View Tasks
   - Display all tasks
   - Show ID, title, and completion status

3. Update Task
   - Modify title and/or description
   - Task identified by ID

4. Delete Task
   - Remove a task using its ID

5. Mark Task Complete / Incomplete
   - Toggle completion state by ID

No additional features (priority, due dates, persistence, etc.) are permitted.

====================================
4. ARCHITECTURE RULES
====================================
- Follow clean code principles
- Separate concerns clearly:
  - Models: data structures
  - Services: business logic
  - CLI: input/output handling
- No business logic inside CLI input loops
- No global mutable state outside controlled services

====================================
5. SPEC-DRIVEN DEVELOPMENT RULES
====================================
- Every feature must be defined in a spec before implementation
- Implementation must strictly follow the approved spec
- Do not invent behavior not described in the spec
- If ambiguity exists, ask for clarification instead of guessing

====================================
6. CODING STANDARDS
====================================
- Use clear, descriptive naming
- Prefer simple and readable code over clever code
- Functions should do one thing
- Avoid premature optimization
- Keep error handling simple and user-friendly

====================================
7. OUTPUT EXPECTATIONS
====================================
- Console output must be human-readable
- Error messages should be clear and actionable
- IDs must be consistent and predictable

====================================
8. MODEL BEHAVIOR RULES
====================================
- Do not overengineer
- Do not add future-phase features

## Response snapshot

<!-- SYNC IMPACT REPORT
Version change: 1.0.0 → 1.1.0
Modified principles: None (completely new constitution)
Added sections: All principles and constraints specific to todo app
Removed sections: Template placeholders
Templates requiring updates:
- ✅ .specify/templates/plan-template.md - Updated to reflect todo app constraints
- ✅ .specify/templates/spec-template.md - Updated for todo app scope
- ✅ .specify/templates/tasks-template.md - Updated for todo app functionality
- ⚠️  .specify/templates/commands/sp.constitution.md - May need review for agent-specific references
Follow-up TODOs: None
-->

# The Evolution of Todo – Phase 1 Constitution

## Core Principles

### I. Spec-Driven Development (NON-NEGOTIABLE)
Every feature must be defined in a spec before implementation. Implementation must strictly follow the approved spec. Do not invent behavior not described in the spec. If ambiguity exists, ask for clarification instead of guessing.
<!-- Following spec-driven development ensures predictable, maintainable outcomes -->

### II. In-Memory Python CLI Application
Application must be strictly in-memory with no file I/O, databases, or network calls. Built using Python 3.13+ with only standard library unless explicitly allowed by specs. Runtime is console/CLI only.
<!-- Ensures simplicity of MVP and clear scope boundaries -->

### III. Core CRUD Functionality Focus
System supports only the defined Phase 1 features: Add Task (with auto-generated unique ID, title, optional description, default incomplete status), View Tasks (show ID, title, completion status), Update Task (modify title/description by ID), Delete Task (remove by ID), Mark Task Complete/Incomplete (toggle by ID).
<!-- Maintains focus on MVP goals and prevents feature creep -->

### IV. Clean Architecture with Separation of Concerns
Follow clean code principles with clear separation: Models (data structures), Services (business logic), CLI (input/output handling). No business logic inside CLI input loops. No global mutable state outside controlled services.
<!-- Ensures maintainable, testable code structure -->

### V. Human-Readable Output and Clear Error Messages
Console output must be human-readable. Error messages should be clear and actionable. IDs must be consistent and predictable.
<!-- Prioritizes user experience and debuggability -->

### VI. Minimalist Implementation
Prefer simple and readable code over clever code. Functions should do one thing. Avoid premature optimization. Keep error handling simple and user-friendly. Do not overengineer. Do not add future-phase features.
<!-- Ensures maintainability and follows YAGNI principles -->

## Technology Constraints
Language: Python 3.13+. Runtime: Console/CLI only. Storage: In-memory only (lists, dictionaries, objects). No databases, no file I/O, no network calls, no external services. Use only Python standard library unless explicitly allowed by specs.

## Functional Scope (Phase 1 Only)
The system must support ONLY the following features:
1. Add Task - Create a task with auto-generated unique ID, required title, optional description, completion status defaulting to incomplete
2. View Tasks - Display all tasks showing ID, title, and completion status
3. Update Task - Modify title and/or description, task identified by ID
4. Delete Task - Remove a task using its ID
5. Mark Task Complete/Incomplete - Toggle completion state by ID
No additional features (priority, due dates, persistence, etc.) are permitted without explicit scope expansion.

## Development Workflow
All implementations must follow the Red-Green-Refactor cycle where applicable. Code reviews must verify compliance with constitution principles. Before implementation, ensure spec alignment. Error handling should be simple but robust. Naming should be clear and descriptive.

## Governance
This constitution supersedes all other practices for the todo application project. Amendments require documentation and team approval. All implementations must verify constitutional compliance during code reviews. Complexity must be justified against minimalist implementation principle. Use this document for runtime development guidance.

**Version**: 1.1.0 | **Ratified**: 2026-02-04 | **Last Amended**: 2026-02-04

## Outcome

- ✅ Impact: Created project constitution for todo app with specific constraints and principles
- 🧪 Tests: none
- 📁 Files: .specify/memory/constitution.md updated
- 🔁 Next prompts: Continue with spec creation for the todo app features
- 🧠 Reflection: Constitution properly defines the scope, technology constraints, and development principles for the todo app MVP

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS - Constitution properly implemented with all required sections
- Prompt variant (if applicable): standard constitution creation
- Next experiment (smallest change to try): Create the feature specification based on this constitution