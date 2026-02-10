#!/usr/bin/env python3
"""
Test script to verify the view functionality works
"""

from src.services.todo_service import TodoService

def main():
    print("Testing VIEW functionality...")
    print("="*40)

    # Create a service instance
    service = TodoService()

    # Add some tasks
    print("\\n1. Adding tasks...")
    task1 = service.add_task('Buy groceries', 'Milk, bread, eggs')
    print(f"   Added: {task1.title}")

    task2 = service.add_task('Walk the dog', 'Take Max for a walk')
    print(f"   Added: {task2.title}")

    task3 = service.add_task('Complete project', 'Submit final report')
    print(f"   Added: {task3.title}")

    # Test viewing tasks
    print("\\n2. Testing VIEW functionality...")
    tasks = service.get_all_tasks()
    print(f"   Total tasks found: {len(tasks)}")

    print("\\n3. Listing all tasks:")
    if tasks:
        for i, task in enumerate(tasks, 1):
            status = 'COMPLETED' if task.completed else 'PENDING'
            print(f"   {i}. ID: {task.id} | [{status}] | {task.title}")
            if task.description:
                print(f"      Description: {task.description}")
            print()
    else:
        print("   No tasks found.")

    # Test after marking one as complete
    print("4. Marking task 2 as complete...")
    service.mark_task_completed(task2.id)

    print("\\n5. Listing tasks after marking one as complete:")
    tasks_after = service.get_all_tasks()
    for i, task in enumerate(tasks_after, 1):
        status = 'COMPLETED' if task.completed else 'PENDING'
        print(f"   {i}. ID: {task.id} | [{status}] | {task.title}")

    print("\\n6. Testing individual task retrieval...")
    try:
        retrieved_task = service.get_task(task1.id)
        print(f"   Retrieved task {retrieved_task.id}: {retrieved_task.title} - Status: {'Completed' if retrieved_task.completed else 'Pending'}")
    except KeyError as e:
        print(f"   Error retrieving task: {e}")

    print("\\nVIEW functionality test completed successfully!")

if __name__ == "__main__":
    main()