# Personal Task Manager
# This program allows a user to add tasks, view tasks,
# mark tasks as completed, and delete tasks.

# A dictionary to store tasks
# Key = task ID, Value = [task description, status]
tasks = {}
task_id = 1  # Unique ID for each task

# Function to display the menu
def show_menu():
    print("\n--- Personal Task Manager ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Exit")

# Function to add a task
def add_task():
    global task_id
    description = input("Enter the task description: ")
    tasks[task_id] = [description, "Not Completed"]
    print(f"Task added with ID {task_id}")
    task_id += 1

# Function to view all tasks
def view_tasks():
    if not tasks:
        print("No tasks found.")
        return
    print("\nCurrent Tasks:")
    for id, (desc, status) in tasks.items():
        print(f"ID: {id} | Task: {desc} | Status: {status}")

# Function to mark a task as completed
def complete_task():
    try:
        id = int(input("Enter the Task ID to mark as completed: "))
        if id in tasks:
            tasks[id][1] = "Completed"
            print(f"Task {id} marked as completed.")
        else:
            print("Task ID not found.")
    except ValueError:
        print("Please enter a valid number for Task ID.")

# Function to delete a task
def delete_task():
    try:
        id = int(input("Enter the Task ID to delete: "))
        if id in tasks:
            del tasks[id]
            print(f"Task {id} deleted.")
        else:
            print("Task ID not found.")
    except ValueError:
        print("Please enter a valid number for Task ID.")

# Main program loop
while True:
    show_menu()
    choice = input("Choose an option (1-5): ")
    
    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        complete_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print("Exiting program. Goodbye!")
        break
    else:
        print("Invalid choice. Please enter a number 1-5.")