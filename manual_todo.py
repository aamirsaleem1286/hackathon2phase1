#!/usr/bin/env python3
"""
Manual Todo App - Interactive interface for adding, deleting, editing, and viewing tasks
"""

from src.services.todo_service import TodoService

def display_menu():
    print("\n" + "="*50)
    print("MANUAL TODO APP")
    print("="*50)
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Edit Task")
    print("4. Delete Task")
    print("5. Mark Task Complete")
    print("6. Mark Task Incomplete")
    print("7. Exit")
    print("-"*50)

def add_task(service):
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
        print(f"Error: {e}")

def view_tasks(service):
    print("\n--- VIEW ALL TASKS ---")
    tasks = service.get_all_tasks()

    if not tasks:
        print("No tasks found.")
        return

    print(f"Found {len(tasks)} task(s):")
    print("-" * 60)
    for task in tasks:
        status = "COMPLETED" if task.completed else "PENDING"
        print(f"ID: {task.id} | [{status}] | Title: {task.title}")
        if task.description:
            print(f"         Description: {task.description}")
        print("-" * 60)

def edit_task(service):
    print("\n--- EDIT TASK ---")
    if not service.get_all_tasks():
        print("No tasks available to edit.")
        return

    try:
        task_id = int(input("Enter task ID to edit: "))
        task = service.get_task(task_id)

        print(f"Current task: {task.title}")
        if task.description:
            print(f"Current description: {task.description}")

        new_title = input(f"Enter new title (current: '{task.title}', press Enter to keep): ").strip()
        new_description = input(f"Enter new description (current: '{task.description if task.description else '(none)'}, press Enter to keep): ").strip()

        update_params = {}
        if new_title:
            update_params['title'] = new_title
        if new_description != '':  # Update description if user provided anything (including empty string)
            update_params['description'] = new_description

        if not update_params:
            print("No changes made.")
            return

        updated_task = service.update_task(task_id, **update_params)
        print(f"✓ Task updated successfully! ID: {updated_task.id}, Title: {updated_task.title}")

    except ValueError:
        print("Error: Please enter a valid task ID (number)")
    except KeyError as e:
        print(f"Error: {e}")

def delete_task(service):
    print("\n--- DELETE TASK ---")
    if not service.get_all_tasks():
        print("No tasks available to delete.")
        return

    try:
        task_id = int(input("Enter task ID to delete: "))
        service.delete_task(task_id)
        print(f"✓ Task {task_id} deleted successfully!")
    except ValueError:
        print("Error: Please enter a valid task ID (number)")
    except KeyError as e:
        print(f"Error: {e}")

def mark_complete(service):
    print("\n--- MARK TASK COMPLETE ---")
    if not service.get_all_tasks():
        print("No tasks available.")
        return

    try:
        task_id = int(input("Enter task ID to mark as complete: "))
        service.mark_task_completed(task_id, completed=True)
        print(f"✓ Task {task_id} marked as complete!")
    except ValueError:
        print("Error: Please enter a valid task ID (number)")
    except KeyError as e:
        print(f"Error: {e}")

def mark_incomplete(service):
    print("\n--- MARK TASK INCOMPLETE ---")
    if not service.get_all_tasks():
        print("No tasks available.")
        return

    try:
        task_id = int(input("Enter task ID to mark as incomplete: "))
        service.mark_task_completed(task_id, completed=False)
        print(f"✓ Task {task_id} marked as incomplete!")
    except ValueError:
        print("Error: Please enter a valid task ID (number)")
    except KeyError as e:
        print(f"Error: {e}")

def main():
    print("Welcome to the Manual Todo App!")
    print("You can now manually add, view, edit, and delete tasks.")

    service = TodoService()

    while True:
        display_menu()
        choice = input("Enter your choice (1-7): ").strip()

        if choice == '1':
            add_task(service)
        elif choice == '2':
            view_tasks(service)
        elif choice == '3':
            edit_task(service)
        elif choice == '4':
            delete_task(service)
        elif choice == '5':
            mark_complete(service)
        elif choice == '6':
            mark_incomplete(service)
        elif choice == '7':
            print("\nThank you for using the Manual Todo App!")
            print("Goodbye!")
            break
        else:
            print("\nInvalid choice. Please enter a number between 1-7.")

if __name__ == "__main__":
    main()