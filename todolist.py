from addtodo import add_todo
from viewtask import view_tasks
from completetask import complete_task
from deletetask import delete_task
from storage import save_todos, load_todos
from task_counter import task_counter
from edit_todo import edit_task

def todo_list():
    try:
        todo = load_todos()
    except Exception as e:
        print(f"Error loading todos: {e}")
        todo = {}

    counter = task_counter(todo)

    while True:
        print("1. Add Todo")
        print("2. View Todos")
        print("3. Complete Todo")
        print("4. Delete Todo")
        print("5. Edit Todo")
        print("6. Exit")

        choice = input("Choose an option (1-6): ")
        if not choice.isdigit() or int(choice) < 1 or int(choice) > 6:
            print("Invalid option, please choose a number between 1 and 6.")
        elif choice == "1":
            counter = add_todo(todo, counter)
            save_todos(todo)
        elif choice == "2":
            view_tasks(todo)
        elif choice == "3":
            complete = complete_task(todo)
            if complete:
                save_todos(todo)
        elif choice == "4":
            delete = delete_task(todo)
            if delete:
                save_todos(todo)
        elif choice == "5":
            edited = edit_task(todo)
            if edited:
                save_todos(todo)
        elif choice == "6": 
            print("Goodbye! Hope to see you again.")
            break
    save_todos(todo)
    return todo