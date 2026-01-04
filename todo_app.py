"""
Todo List Application
Phase I Implementation

This application provides a console-based todo list with in-memory storage.
It supports adding, viewing, updating, deleting, and marking tasks as complete/incomplete.
"""

# Global variables for in-memory data storage
tasks = []  # List to store task dictionaries
next_id = 1  # Counter for generating unique task IDs


def add_task(description):
    """Add a new task to the in-memory list with auto-generated ID and incomplete status.

    Args:
        description (str): The task description

    Returns:
        int: The ID of the newly created task
    """
    global next_id

    # Create a new task dictionary
    task = {
        'id': next_id,
        'description': description,
        'status': False  # Default to incomplete
    }

    # Add the task to the list
    tasks.append(task)

    # Increment the ID counter for the next task
    task_id = next_id
    next_id += 1

    return task_id


def view_tasks():
    """Display all tasks with their ID, description, and status."""
    if not tasks:
        print("No tasks in the list")
        return

    # Sort tasks by ID for consistent display
    sorted_tasks = sorted(tasks, key=lambda x: x['id'])

    for task in sorted_tasks:
        status_symbol = "X" if task['status'] else " "
        status_text = "complete" if task['status'] else "incomplete"
        print(f"ID: {task['id']} - [{status_symbol}] {task['description']} ({status_text})")


def update_task(task_id, new_description):
    """Update an existing task's description by ID.

    Args:
        task_id (int): The ID of the task to update
        new_description (str): The new description for the task

    Returns:
        bool: True if the task was updated, False otherwise
    """
    for task in tasks:
        if task['id'] == task_id:
            task['description'] = new_description
            return True
    return False


def delete_task(task_id):
    """Remove a task from the in-memory list by ID.

    Args:
        task_id (int): The ID of the task to delete

    Returns:
        bool: True if the task was deleted, False otherwise
    """
    global tasks
    initial_length = len(tasks)

    # Create a new list without the task that has the specified ID
    tasks = [task for task in tasks if task['id'] != task_id]

    # Return True if a task was removed, False otherwise
    return len(tasks) < initial_length


def toggle_task_status(task_id):
    """Toggle a task's completion status between complete/incomplete.

    Args:
        task_id (int): The ID of the task to toggle

    Returns:
        bool: True if the task status was toggled, False otherwise
    """
    for task in tasks:
        if task['id'] == task_id:
            task['status'] = not task['status']  # Toggle the status
            return True
    return False


def validate_task_id(task_id):
    """Validate if a task ID exists in the tasks list.

    Args:
        task_id (int): The ID to validate

    Returns:
        bool: True if the ID exists, False otherwise
    """
    for task in tasks:
        if task['id'] == task_id:
            return True
    return False


def main():
    """Main function to run the todo application."""
    print("Todo List Application")
    print("=====================")
    print("Phase I - In-Memory Console Application")
    print()

    # Main application loop will be implemented here
    while True:
        display_menu()
        try:
            choice = int(input("Choose an option (1-6): "))

            if choice == 1:
                handle_add_task()
            elif choice == 2:
                handle_view_tasks()
            elif choice == 3:
                handle_update_task()
            elif choice == 4:
                handle_delete_task()
            elif choice == 5:
                handle_toggle_task_status()
            elif choice == 6:
                print("Exiting application. Goodbye!")
                break
            else:
                display_error("Invalid option. Please choose 1-6.")
        except ValueError:
            display_error("Invalid input. Please enter a number.")
        except KeyboardInterrupt:
            print("\nExiting application. Goodbye!")
            break


def display_menu():
    """Display the main menu options."""
    print("\nTodo List Application")
    print("=====================")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete/Incomplete")
    print("6. Exit")
    print()


def display_error(message):
    """Display an error message."""
    print(f"Error: {message}")


def handle_add_task():
    """Handle the add task flow."""
    description = input("Enter task description: ").strip()

    if not description:
        display_error("Task description cannot be empty")
        return

    task_id = add_task(description)
    print(f"Task added successfully with ID: {task_id}")


def handle_view_tasks():
    """Handle the view tasks flow."""
    view_tasks()


def handle_update_task():
    """Handle the update task flow."""
    try:
        task_id = int(input("Enter task ID to update: "))
    except ValueError:
        display_error("Invalid task ID. Please enter a number.")
        return

    if not validate_task_id(task_id):
        display_error(f"Task with ID {task_id} does not exist")
        return

    new_description = input("Enter new task description: ").strip()

    if not new_description:
        display_error("Task description cannot be empty")
        return

    update_task(task_id, new_description)
    print("Task updated successfully")


def handle_delete_task():
    """Handle the delete task flow."""
    try:
        task_id = int(input("Enter task ID to delete: "))
    except ValueError:
        display_error("Invalid task ID. Please enter a number.")
        return

    if not validate_task_id(task_id):
        display_error(f"Task with ID {task_id} does not exist")
        return

    delete_task(task_id)
    print("Task deleted successfully")


def handle_toggle_task_status():
    """Handle the toggle task status flow."""
    try:
        task_id = int(input("Enter task ID to toggle status: "))
    except ValueError:
        display_error("Invalid task ID. Please enter a number.")
        return

    if not validate_task_id(task_id):
        display_error(f"Task with ID {task_id} does not exist")
        return

    toggle_task_status(task_id)
    print("Task status updated successfully")


if __name__ == "__main__":
    main()