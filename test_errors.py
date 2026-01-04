"""
Test error handling for the Todo List Application
"""
import sys
import io
from contextlib import redirect_stdout
import todo_app

def test_error_handling():
    """Test error handling functionality"""
    print("Testing error handling...")
    
    # Reset tasks
    todo_app.tasks = []
    todo_app.next_id = 1
    
    # Test 1: Update non-existent task
    print("\nTest 1: Update non-existent task")
    success = todo_app.update_task(999, "Non-existent task")
    print(f"Update non-existent task returned: {success}")
    assert success == False
    
    # Test 2: Delete non-existent task
    print("\nTest 2: Delete non-existent task")
    success = todo_app.delete_task(999)
    print(f"Delete non-existent task returned: {success}")
    assert success == False
    
    # Test 3: Toggle non-existent task
    print("\nTest 3: Toggle non-existent task")
    success = todo_app.toggle_task_status(999)
    print(f"Toggle non-existent task returned: {success}")
    assert success == False
    
    # Test 4: Validate non-existent task ID
    print("\nTest 4: Validate non-existent task ID")
    exists = todo_app.validate_task_id(999)
    print(f"Validate non-existent task ID returned: {exists}")
    assert exists == False
    
    # Test 5: View empty task list
    print("\nTest 5: View empty task list")
    f = io.StringIO()
    with redirect_stdout(f):
        todo_app.view_tasks()
    output = f.getvalue()
    print(f"Output for empty list: '{output.strip()}'")
    assert "No tasks in the list" in output
    
    # Test 6: Add valid task
    print("\nTest 6: Add valid task")
    task_id = todo_app.add_task("Valid task")
    print(f"Added task with ID: {task_id}")
    assert task_id == 1
    assert len(todo_app.tasks) == 1
    
    # Test 7: Validate existing task ID
    print("\nTest 7: Validate existing task ID")
    exists = todo_app.validate_task_id(1)
    print(f"Validate existing task ID returned: {exists}")
    assert exists == True
    
    # Test 8: Toggle task status
    print("\nTest 8: Toggle task status")
    initial_status = todo_app.tasks[0]['status']
    success = todo_app.toggle_task_status(1)
    new_status = todo_app.tasks[0]['status']
    print(f"Toggle status returned: {success}, initial: {initial_status}, new: {new_status}")
    assert success == True
    assert new_status != initial_status  # Status should be toggled
    
    # Test 9: Update existing task
    print("\nTest 9: Update existing task")
    success = todo_app.update_task(1, "Updated valid task")
    print(f"Update existing task returned: {success}")
    assert success == True
    assert todo_app.tasks[0]['description'] == "Updated valid task"
    
    print("\nAll error handling tests passed!")

if __name__ == "__main__":
    test_error_handling()