def complete_task(todo):
    if not todo:
        print("No todos to complete.")
    else:
        task_number = input("Enter the task number you want to complete: ")
        if task_number.isdigit() and int(task_number) > 0:
            target_key = f"Task_{int(task_number)}"
            if target_key in todo and todo[target_key]["status"] == "pending":
                todo[target_key]["status"] = "completed"
                print(f"Task {task_number} marked as completed.")
            else:
                print("Task not found or already completed.")
        else:
            print("Invalid task number, Enter a valid task number!")
