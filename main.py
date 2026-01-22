from task_service import TaskService

def main():
    service = TaskService()

    while True:
        print("\n--- To-Do List Application ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            desc = input("Enter task description: ")
            service.add_task(desc)
        elif choice == "2":
            service.view_tasks()
        elif choice == "3":
            try:
                task_id = int(input("Enter task ID to complete: "))
                service.complete_task(task_id)
            except ValueError:
                print("Enter a valid number.")
        elif choice == "4":
            try:
                task_id = int(input("Enter task ID to delete: "))
                service.delete_task(task_id)
            except ValueError:
                print("Enter a valid number.")
        elif choice == "5":
            print("Exiting application...")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()