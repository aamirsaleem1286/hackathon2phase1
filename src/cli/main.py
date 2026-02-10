#!/usr/bin/env python3
"""
Main CLI application for the todo app.
Handles user input/output and delegates all business logic to TodoService (per SP.PLAN architecture).
Provides user-friendly error messages without technical details (per clarifications).
"""

import sys
import argparse
from typing import List
from ..services.todo_service import TodoService


class TodoCLI:
    """
    Handles user input/output and delegates all business logic to TodoService (per SP.PLAN architecture).
    Provides user-friendly error messages without technical details (per clarifications).
    """

    def __init__(self):
        """Initialize the CLI with a TodoService instance."""
        self.service = TodoService()

    def run(self):
        """Starts the interactive CLI loop."""
        print("Welcome to the Todo App!")
        print("Commands: add, list, update, delete, complete, incomplete, quit")

        while True:
            try:
                command = input("\nEnter command: ").strip().lower()

                if command == 'quit' or command == 'exit':
                    print("Goodbye!")
                    break
                elif command == 'add':
                    self.add_task_interactive()
                elif command == 'list':
                    self.list_tasks_interactive()
                elif command == 'update':
                    self.update_task_interactive()
                elif command == 'delete':
                    self.delete_task_interactive()
                elif command == 'complete':
                    self.complete_task_interactive()
                elif command == 'incomplete':
                    self.incomplete_task_interactive()
                else:
                    print("Unknown command. Available commands: add, list, update, delete, complete, incomplete, quit")
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except Exception as e:
                print(f"Error: {self.format_error_message(str(e))}")

    def format_error_message(self, error: str) -> str:
        """Format error messages to be user-friendly without technical details."""
        # Provide generic error messages instead of technical details
        if "No task found with ID" in error:
            return "Task not found. Please check the task ID and try again."
        elif "Title cannot be empty" in error:
            return "Task title cannot be empty. Please provide a title."
        elif "Title exceeds maximum length" in error:
            return "Task title is too long. Please keep it under 200 characters."
        elif "Description exceeds maximum length" in error:
            return "Task description is too long. Please keep it under 1000 characters."
        else:
            return f"Operation failed: {str(error)}"

    def add_task_interactive(self):
        """Interactive method to add a task via user input."""
        try:
            title = input("Enter task title: ").strip()
            if not title:
                print("Error: Task title cannot be empty.")
                return

            description = input("Enter task description (optional, press Enter to skip): ").strip()

            task = self.service.add_task(title, description)
            print(f"Task added successfully! ID: {task.id}, Title: {task.title}")
        except Exception as e:
            print(f"Error: {self.format_error_message(str(e))}")

    def list_tasks_interactive(self):
        """Interactive method to list all tasks with clear status indicators."""
        try:
            tasks = self.service.get_all_tasks()
            if not tasks:
                print("No tasks found.")
                return

            print("\nYour Tasks:")
            print("-" * 50)
            for task in tasks:
                status = "✓ Completed" if task.completed else "○ Pending"
                print(f"{task.id}. [{status}] {task.title}")
                if task.description:
                    print(f"    Description: {task.description}")
                print()
        except Exception as e:
            print(f"Error: {self.format_error_message(str(e))}")

    def update_task_interactive(self):
        """Interactive method to update a task."""
        try:
            task_id_str = input("Enter task ID to update: ").strip()
            if not task_id_str.isdigit():
                print("Error: Task ID must be a number.")
                return

            task_id = int(task_id_str)

            # Get current task to show current values
            task = self.service.get_task(task_id)
            print(f"Current task: {task.title}")
            if task.description:
                print(f"Current description: {task.description}")

            new_title = input(f"Enter new title (current: '{task.title}', press Enter to keep current): ").strip()
            new_description = input(f"Enter new description (current: '{task.description if task.description else '(none)'}, press Enter to keep current): ").strip()

            # Prepare update parameters
            update_params = {}
            if new_title:
                update_params['title'] = new_title
            if new_description:  # Allow empty description to be set
                update_params['description'] = new_description

            if not update_params:
                print("No changes made.")
                return

            updated_task = self.service.update_task(task_id, **update_params)
            print(f"Task updated successfully! ID: {updated_task.id}, Title: {updated_task.title}")
        except Exception as e:
            print(f"Error: {self.format_error_message(str(e))}")

    def delete_task_interactive(self):
        """Interactive method to delete a task."""
        try:
            task_id_str = input("Enter task ID to delete: ").strip()
            if not task_id_str.isdigit():
                print("Error: Task ID must be a number.")
                return

            task_id = int(task_id_str)
            self.service.delete_task(task_id)
            print(f"Task {task_id} deleted successfully.")
        except Exception as e:
            print(f"Error: {self.format_error_message(str(e))}")

    def complete_task_interactive(self):
        """Interactive method to mark a task as complete."""
        try:
            task_id_str = input("Enter task ID to mark as complete: ").strip()
            if not task_id_str.isdigit():
                print("Error: Task ID must be a number.")
                return

            task_id = int(task_id_str)
            task = self.service.mark_task_completed(task_id, completed=True)
            print(f"Task {task_id} marked as complete.")
        except Exception as e:
            print(f"Error: {self.format_error_message(str(e))}")

    def incomplete_task_interactive(self):
        """Interactive method to mark a task as incomplete."""
        try:
            task_id_str = input("Enter task ID to mark as incomplete: ").strip()
            if not task_id_str.isdigit():
                print("Error: Task ID must be a number.")
                return

            task_id = int(task_id_str)
            task = self.service.mark_task_completed(task_id, completed=False)
            print(f"Task {task_id} marked as incomplete.")
        except Exception as e:
            print(f"Error: {self.format_error_message(str(e))}")


def main():
    """Main entry point for the application."""
    parser = argparse.ArgumentParser(description='Todo CLI Application')
    parser.add_argument('command', nargs='?', help='Command to execute (add, list, update, delete, complete, incomplete)')
    parser.add_argument('args', nargs='*', help='Arguments for the command')

    args = parser.parse_args()

    cli = TodoCLI()

    if args.command:
        # Execute command-line arguments
        try:
            if args.command == 'add':
                if len(args.args) < 1:
                    print("Usage: python -m src.cli.main add 'title' ['description']")
                    return
                title = args.args[0]
                description = args.args[1] if len(args.args) > 1 else ""
                task = cli.service.add_task(title, description)
                print(f"Task added successfully! ID: {task.id}, Title: {task.title}")
            elif args.command == 'list':
                tasks = cli.service.get_all_tasks()
                if not tasks:
                    print("No tasks found.")
                else:
                    print("\nYour Tasks:")
                    print("-" * 50)
                    for task in tasks:
                        status = "✓ Completed" if task.completed else "○ Pending"
                        print(f"{task.id}. [{status}] {task.title}")
                        if task.description:
                            print(f"    Description: {task.description}")
                        print()
            elif args.command == 'update':
                if len(args.args) < 2:
                    print("Usage: python -m src.cli.main update task_id 'new_title' ['new_description']")
                    return
                task_id = int(args.args[0])
                new_title = args.args[1]
                new_description = args.args[2] if len(args.args) > 2 else None

                update_params = {'title': new_title}
                if new_description is not None:
                    update_params['description'] = new_description

                updated_task = cli.service.update_task(task_id, **update_params)
                print(f"Task updated successfully! ID: {updated_task.id}, Title: {updated_task.title}")
            elif args.command == 'delete':
                if len(args.args) < 1:
                    print("Usage: python -m src.cli.main delete task_id")
                    return
                task_id = int(args.args[0])
                cli.service.delete_task(task_id)
                print(f"Task {task_id} deleted successfully.")
            elif args.command == 'complete':
                if len(args.args) < 1:
                    print("Usage: python -m src.cli.main complete task_id")
                    return
                task_id = int(args.args[0])
                cli.service.mark_task_completed(task_id, completed=True)
                print(f"Task {task_id} marked as complete.")
            elif args.command == 'incomplete':
                if len(args.args) < 1:
                    print("Usage: python -m src.cli.main incomplete task_id")
                    return
                task_id = int(args.args[0])
                cli.service.mark_task_completed(task_id, completed=False)
                print(f"Task {task_id} marked as incomplete.")
            else:
                print(f"Unknown command: {args.command}")
                print("Available commands: add, list, update, delete, complete, incomplete")
        except ValueError as e:
            print(f"Invalid argument: {e}")
        except Exception as e:
            print(f"Error: {cli.format_error_message(str(e))}")
    else:
        # Run interactive mode
        cli.run()


if __name__ == "__main__":
    main()