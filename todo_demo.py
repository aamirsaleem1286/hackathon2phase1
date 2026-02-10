#!/usr/bin/env python3
"""
Simple Todo App Demo - Easy to run command-line interface
This script demonstrates all the functionality of the Todo App
"""

from src.services.todo_service import TodoService

def display_menu():
    print("\n" + "="*50)
    print("TODO APP - SIMPLE DEMO")
    print("="*50)
    print("1. Add Task")
    print("2. List All Tasks")
    print("3. Update Task")
    print("4. Mark Task Complete")
    print("5. Mark Task Incomplete")
    print("6. Delete Task")
    print("7. Exit")
    print("-"*50)

def add_task_demo(service):
    print("\n--- ADD TASK ---")
    title = input("Enter task title: ").strip()
    if not title:
        print("Error: Title cannot be empty!")
        return

    description = input("Enter task description (optional, press Enter to skip): ").strip()

    try:
        task = service.add_task(title, description)
        print(f"✓ Task added successfully! ID: {task.id}, Title: {task.title}")
    except ValueError as e:
        print(f"✗ Error: {e}")

def list_tasks_demo(service):
    print("\n--- LIST ALL TASKS ---")
    tasks = service.get_all_tasks()

    if not tasks:
        print("No tasks found.")
        return

    print(f"Found {len(tasks)} task(s):")
    print("-" * 60)
    for task in tasks:
        status = "✓ COMPLETED" if task.completed else "○ PENDING"
        print(f"ID: {task.id} | [{status}] | Title: {task.title}")
        if task.description:
            print(f"         Description: {task.description}")
        print("-" * 60)

def update_task_demo(service):
    print("\n--- UPDATE TASK ---")
    if not service.get_all_tasks():
        print("No tasks available to update.")
        return

    try:
        task_id = int(input("Enter task ID to update: "))
        task = service.get_task(task_id)

        print(f"Current task: {task.title}")
        if task.description:
            print(f"Current description: {task.description}")

        new_title = input(f"Enter new title (current: '{task.title}', press Enter to keep): ").strip()
        new_description = input(f"Enter new description (current: '{task.description if task.description else '(none)'}, press Enter to keep): ").strip()

        update_params = {}
        if new_title:
            update_params['title'] = new_title
        if new_description:  # Allow empty description to be set
            update_params['description'] = new_description

        if not update_params:
            print("No changes made.")
            return

        updated_task = service.update_task(task_id, **update_params)
        print(f"✓ Task updated successfully! ID: {updated_task.id}, Title: {updated_task.title}")

    except ValueError:
        print("✗ Error: Please enter a valid task ID (number)")
    except KeyError as e:
        print(f"✗ Error: {e}")

def mark_complete_demo(service):
    print("\n--- MARK TASK COMPLETE ---")
    if not service.get_all_tasks():
        print("No tasks available.")
        return

    try:
        task_id = int(input("Enter task ID to mark as complete: "))
        task = service.mark_task_completed(task_id, completed=True)
        print(f"✓ Task {task_id} marked as complete!")
    except ValueError:
        print("✗ Error: Please enter a valid task ID (number)")
    except KeyError as e:
        print(f"✗ Error: {e}")

def mark_incomplete_demo(service):
    print("\n--- MARK TASK INCOMPLETE ---")
    if not service.get_all_tasks():
        print("No tasks available.")
        return

    try:
        task_id = int(input("Enter task ID to mark as incomplete: "))
        task = service.mark_task_completed(task_id, completed=False)
        print(f"✓ Task {task_id} marked as incomplete!")
    except ValueError:
        print("✗ Error: Please enter a valid task ID (number)")
    except KeyError as e:
        print(f"✗ Error: {e}")

def delete_task_demo(service):
    print("\n--- DELETE TASK ---")
    if not service.get_all_tasks():
        print("No tasks available to delete.")
        return

    try:
        task_id = int(input("Enter task ID to delete: "))
        service.delete_task(task_id)
        print(f"✓ Task {task_id} deleted successfully!")
    except ValueError:
        print("✗ Error: Please enter a valid task ID (number)")
    except KeyError as e:
        print(f"✗ Error: {e}")

def main():
    print("Welcome to the Todo App Demo!")
    print("This is a simple demo to test all features without complex setup.")

    service = TodoService()

    while True:
        display_menu()
        choice = input("Enter your choice (1-7): ").strip()

        if choice == '1':
            add_task_demo(service)
        elif choice == '2':
            list_tasks_demo(service)
        elif choice == '3':
            update_task_demo(service)
        elif choice == '4':
            mark_complete_demo(service)
        elif choice == '5':
            mark_incomplete_demo(service)
        elif choice == '6':
            delete_task_demo(service)
        elif choice == '7':
            print("\nThank you for using the Todo App Demo!")
            print("Goodbye!")
            break
        else:
            print("\n✗ Invalid choice. Please enter a number between 1-7.")

if __name__ == "__main__":
    main()