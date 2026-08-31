def view_tasks(todo):
    if not todo:
        print("No todos to display.")
    else:
        print("Todos:")
        for key, value in todo.items():
            print(f"{key}. {value['task']} - {value['status']}")
