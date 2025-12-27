from todo.task_manager import TaskManager


def print_menu():
    """Prints the main menu."""
    print("\nWelcome to the Todo App!")
    print("\nMenu:")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task as Complete/Incomplete")
    print("6. Exit\n")


def get_task_id_from_user() -> int | None:
    """Gets a task ID from the user and handles input validation."""
    try:
        task_id = int(input("Enter task ID: "))
        return task_id
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return None

def main():
    """Main function to run the CLI application."""
    task_manager = TaskManager()

    while True:
        print_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            title = input("Enter task title: ")
            if not title:
                print("Title cannot be empty.")
                continue
            description = input("Enter task description: ")
            task_manager.add_task(title, description)
            print("Task added successfully!")
        elif choice == "2":
            tasks = task_manager.get_all_tasks()
            if not tasks:
                print("No tasks to show.")
            else:
                print("\n--- Task List ---")
                for task in tasks:
                    print(f"ID: {task.task_id}")
                    print(f"Title: {task.title}")
                    print(f"Description: {task.description}")
                    print(f"Status: {task.status}")
                    print("-----------------")
        elif choice == "3":
            task_id = get_task_id_from_user()
            if task_id is not None:
                task = task_manager.find_task_by_id(task_id)
                if task:
                    new_title = input(f"Enter new title (current: {task.title}): ")
                    if not new_title:
                        print("Title cannot be empty.")
                        continue
                    new_description = input(f"Enter new description (current: {task.description}): ")
                    updated_task = task_manager.update_task(task_id, new_title, new_description)
                    print(f"Task '{updated_task.title}' updated successfully.")
                else:
                    print("Task ID not found.")
        elif choice == "4":
            task_id = get_task_id_from_user()
            if task_id is not None:
                if task_manager.delete_task(task_id):
                    print("Task deleted successfully.")
                else:
                    print("Task ID not found.")
        elif choice == "5":
            task_id = get_task_id_from_user()
            if task_id is not None:
                updated_task = task_manager.toggle_task_status(task_id)
                if updated_task:
                    print(f"Task '{updated_task.title}' status updated to '{updated_task.status}'.")
                else:
                    print("Task ID not found.")

        elif choice == "6":
            print("Exiting Todo App.")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
