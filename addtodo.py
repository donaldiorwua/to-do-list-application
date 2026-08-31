def add_todo(todo, counter):
    item = input("Enter an item to a list: ")
    if not item.strip():
        print("Invalid input, please enter a valid item.")
    else:
        counter += 1
        todo[f"Task_{counter}"] = {"task": item, "status": "pending"}
    return counter