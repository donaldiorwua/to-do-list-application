import json

def save_todos(todo):
    with open("todos.json", "w") as file:
        json.dump(todo, file)

def load_todos():
    try:
        with open("todos.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}
