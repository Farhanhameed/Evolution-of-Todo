"""
Test script for the Todo List Application
This script tests all functionality without user interaction
"""
import sys
import io
from contextlib import redirect_stdout, redirect_stderr
import todo_app

def test_add_task():
    """Test adding a task"""
    print("Testing add_task function...")
    
    # Reset tasks for clean test
    todo_app.tasks = []
    todo_app.next_id = 1
    
    task_id = todo_app.add_task("Test task")
    assert len(todo_app.tasks) == 1
    assert todo_app.tasks[0]['id'] == 1
    assert todo_app.tasks[0]['description'] == "Test task"
    assert todo_app.tasks[0]['status'] == False
    print("PASS: Add task test passed")


def test_view_tasks():
    """Test viewing tasks"""
    print("Testing view_tasks function...")
    
    # Reset and add a task
    todo_app.tasks = []
    todo_app.next_id = 1
    todo_app.add_task("Test task")
    
    # Capture output
    f = io.StringIO()
    with redirect_stdout(f):
        todo_app.view_tasks()
    output = f.getvalue()
    
    assert "Test task" in output
    assert "[ ]" in output  # Incomplete task
    print("PASS: View tasks test passed")

    # Test empty list
    todo_app.tasks = []
    f = io.StringIO()
    with redirect_stdout(f):
        todo_app.view_tasks()
    output = f.getvalue()

    assert "No tasks in the list" in output
    print("PASS: Empty list test passed")


def test_update_task():
    """Test updating a task"""
    print("Testing update_task function...")

    # Reset and add a task
    todo_app.tasks = []
    todo_app.next_id = 1
    task_id = todo_app.add_task("Original task")

    # Update the task
    success = todo_app.update_task(task_id, "Updated task")
    assert success == True
    assert todo_app.tasks[0]['description'] == "Updated task"
    print("PASS: Update task test passed")

    # Test updating non-existent task
    success = todo_app.update_task(999, "Non-existent task")
    assert success == False
    print("PASS: Update non-existent task test passed")


def test_delete_task():
    """Test deleting a task"""
    print("Testing delete_task function...")

    # Reset and add a task
    todo_app.tasks = []
    todo_app.next_id = 1
    task_id = todo_app.add_task("Test task to delete")

    # Delete the task
    success = todo_app.delete_task(task_id)
    assert success == True
    assert len(todo_app.tasks) == 0
    print("PASS: Delete task test passed")

    # Test deleting non-existent task
    success = todo_app.delete_task(999)
    assert success == False
    print("PASS: Delete non-existent task test passed")


def test_toggle_task_status():
    """Test toggling task status"""
    print("Testing toggle_task_status function...")

    # Reset and add a task
    todo_app.tasks = []
    todo_app.next_id = 1
    task_id = todo_app.add_task("Test task")

    # Task should start as incomplete (False)
    assert todo_app.tasks[0]['status'] == False

    # Toggle to complete
    success = todo_app.toggle_task_status(task_id)
    assert success == True
    assert todo_app.tasks[0]['status'] == True
    print("PASS: Toggle task to complete test passed")

    # Toggle back to incomplete
    success = todo_app.toggle_task_status(task_id)
    assert success == True
    assert todo_app.tasks[0]['status'] == False
    print("PASS: Toggle task to incomplete test passed")

    # Test toggling non-existent task
    success = todo_app.toggle_task_status(999)
    assert success == False
    print("PASS: Toggle non-existent task test passed")


def test_validate_task_id():
    """Test validating task ID"""
    print("Testing validate_task_id function...")

    # Reset and add a task
    todo_app.tasks = []
    todo_app.next_id = 1
    task_id = todo_app.add_task("Test task")

    # Validate existing task
    exists = todo_app.validate_task_id(task_id)
    assert exists == True
    print("PASS: Validate existing task test passed")

    # Validate non-existent task
    exists = todo_app.validate_task_id(999)
    assert exists == False
    print("PASS: Validate non-existent task test passed")


def run_all_tests():
    """Run all tests"""
    print("Running all tests for Todo List Application...\n")

    test_add_task()
    test_view_tasks()
    test_update_task()
    test_delete_task()
    test_toggle_task_status()
    test_validate_task_id()

    print("\nPASS: All tests passed! The application is working correctly.")


if __name__ == "__main__":
    run_all_tests()