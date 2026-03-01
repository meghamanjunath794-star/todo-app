import os

FILE_NAME = "tasks.txt"

# Function to add task
def add_task():
    task = input("Enter new task: ")
    with open(FILE_NAME, "a") as file:
        file.write(task + "\n")
    print("Task added successfully!\n")

# Function to view tasks
def view_tasks():
    if not os.path.exists(FILE_NAME):
        print("No tasks found.\n")
        return

    with open(FILE_NAME, "r") as file:
        tasks = file.readlines()

    if len(tasks) == 0:
        print("No tasks available.\n")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task.strip()}")
        print()

# Function to delete task
def delete_task():
    if not os.path.exists(FILE_NAME):
        print("No tasks to delete.\n")
        return

    with open(FILE_NAME, "r") as file:
        tasks = file.readlines()

    view_tasks()
    try:
        task_number = int(input("Enter task number to delete: "))
        if 1 <= task_number <= len(tasks):
            tasks.pop(task_number - 1)

            with open(FILE_NAME, "w") as file:
                file.writelines(tasks)

            print("Task deleted successfully!\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Please enter a valid number.\n")

# Main menu
while True:
    print("==== TO-DO LIST ====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        delete_task()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Try again.\n")