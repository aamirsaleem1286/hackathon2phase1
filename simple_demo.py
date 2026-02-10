#!/usr/bin/env python3
"""
Simple demo to show all Todo App functionality
"""

from src.services.todo_service import TodoService

def main():
    print("TODO APP - SIMPLE DEMO")
    print("="*50)

    # Create service instance
    service = TodoService()

    print("\n1. ADDING TASKS...")
    task1 = service.add_task('Buy groceries', 'Milk, bread, eggs, fruits')
    print(f"   [OK] Added: ID {task1.id} - {task1.title}")

    task2 = service.add_task('Walk the dog', 'Take Max for a walk in the park')
    print(f"   [OK] Added: ID {task2.id} - {task2.title}")

    task3 = service.add_task('Complete project', 'Finish the todo app implementation')
    print(f"   [OK] Added: ID {task3.id} - {task3.title}")

    print(f"\n   Total tasks: {len(service.get_all_tasks())}")

    print("\n2. LISTING ALL TASKS...")
    tasks = service.get_all_tasks()
    for task in tasks:
        status = 'COMPLETED' if task.completed else 'PENDING'
        print(f"   {task.id}. [{status}] {task.title}")
        if task.description:
            print(f"      Description: {task.description}")

    print("\n3. UPDATING A TASK...")
    updated_task = service.update_task(task1.id, title='Buy groceries and cook dinner', description='Milk, bread, eggs, fruits - prepare dinner')
    print(f"   [OK] Updated: ID {updated_task.id} - {updated_task.title}")

    print("\n4. MARKING A TASK AS COMPLETE...")
    completed_task = service.mark_task_completed(task2.id)
    print(f"   [OK] Marked task {completed_task.id} as COMPLETE")

    print("\n5. VERIFYING STATUS CHANGES...")
    for task in service.get_all_tasks():
        status = 'COMPLETED' if task.completed else 'PENDING'
        print(f"   {task.id}. [{status}] {task.title}")

    print("\n6. DELETING A TASK...")
    service.delete_task(task3.id)
    print(f"   [OK] Deleted task {task3.id}")

    print("\n7. FINAL TASK LIST...")
    final_tasks = service.get_all_tasks()
    print(f"   Remaining tasks: {len(final_tasks)}")
    for task in final_tasks:
        status = 'COMPLETED' if task.completed else 'PENDING'
        print(f"   {task.id}. [{status}] {task.title}")

    print("\n8. TESTING VALIDATION...")
    try:
        service.add_task('')  # This should fail
        print("   [ERROR] Validation failed - empty title was allowed")
    except ValueError as e:
        print(f"   [OK] Validation working: {e}")

    try:
        service.add_task('A' * 201)  # This should fail - too long
        print("   [ERROR] Validation failed - long title was allowed")
    except ValueError as e:
        print(f"   [OK] Validation working: {e}")

    print("\n" + "="*50)
    print("SIMPLE DEMO COMPLETE - ALL FEATURES WORKING!")
    print("="*50)

if __name__ == "__main__":
    main()