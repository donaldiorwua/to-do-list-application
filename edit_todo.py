def edit_task(todo):
    if not todo:
        print("No todos to edit.")
    else:
        task_number = input("Enter the task number you want to edit: ")
        if task_number.isdigit() and int(task_number) > 0:
            target_key = f"Task_{int(task_number)}"
            if target_key in todo:
                new_task = input("Enter the new task description: ")
                if not new_task.strip():
                    print("Task description cannot be empty.")
                    return
                todo[target_key]["task"] = new_task
                print(f"Task {task_number} updated.")
            else:
                print("Task not found.")
        else:
            print("Invalid task number, Enter a valid task number!")