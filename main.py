from task_manager import TaskManager


def menu():
    print("\n=== TASKFLOW MANAGER ===")
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Update Task Status")
    print("4. Delete Task")
    print("5. Exit")


def main():
    manager = TaskManager()

    while True:
        menu()
        choice = input("Select an option: ")

        if choice == "1":
            title = input("Title: ")
            description = input("Description: ")
            manager.add_task(title, description)
            print("Task added successfully.")

        elif choice == "2":
            tasks = manager.list_tasks()
            for task in tasks:
                print(task)

        elif choice == "3":
            task_id = int(input("Task ID: "))
            status = input("New Status (Pending/Completed): ")
            if manager.update_task(task_id, status):
                print("Task updated.")
            else:
                print("Task not found.")

        elif choice == "4":
            task_id = int(input("Task ID: "))
            manager.delete_task(task_id)
            print("Task deleted.")

        elif choice == "5":
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()