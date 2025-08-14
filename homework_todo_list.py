# Homework: Todo List App

# A list to store all the tasks
tasks = []

def show_menu():
    """Prints the menu of options."""
    print("\n--- To-Do List Menu ---")
    print("1. Add a task")
    print("2. View all tasks")
    print("3. Remove a task")
    print("4. Quit")

def add_task():
    """Prompts the user for a task and adds it to the list."""
    # TODO: Get input from the user for the new task.
    # TODO: Add the task to the global `tasks` list.
    print("Task added!")

def view_tasks():
    """Views all tasks in the list."""
    print("\n--- Your Tasks ---")
    # TODO: Check if the tasks list is empty. If so, print "Your to-do list is empty."
    # TODO: If not empty, loop through the tasks list and print each task
    # with its number (starting from 1). e.g., "1: Buy milk"
    pass # Placeholder

def remove_task():
    """Removes a task from the list."""
    view_tasks() # Show tasks so user can see which one to remove
    # TODO: Check if the tasks list is empty. If so, print a message and return.
    # TODO: Prompt the user for the number of the task to remove.
    # TODO: Convert the input to an integer. Use a try-except block to handle invalid input.
    # TODO: Validate that the number is within the valid range of tasks.
    # TODO: Remove the correct task from the list (remember list indices start at 0).
    print("Task removed!")


# --- Main Program Loop ---
while True:
    show_menu()
    choice = input("Enter your choice (1-4): ")

    if choice == '1':
        add_task()
    elif choice == '2':
        view_tasks()
    elif choice == '3':
        remove_task()
    elif choice == '4':
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 4.")

