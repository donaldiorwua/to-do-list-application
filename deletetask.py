def delete_task(todo):
    if not todo:
        print("No todos to delete.")
    else:
        task_number = input("Enter the task number you want to delete: ")
        if task_number.isdigit() and int(task_number) > 0:
            target_key = f"Task_{int(task_number)}"
            if target_key in todo:
                del todo[target_key]
                print(f"Task {task_number} deleted.")
            else:
                print("Task not found.")
        else:
            print("Invalid task number, Enter a valid task number!")
