# To-Do List Application

A simple, menu-driven to-do list application written in Python. Tasks are stored locally in a JSON file, so they remain available between program sessions.

## Features

- Add new tasks
- View all tasks with their current status
- Mark pending tasks as completed
- Edit existing task descriptions
- Delete tasks
- Automatically load and save tasks in `todos.json`
- Validate menu selections and task numbers
- Prevent empty task descriptions

## Requirements

- Python 3
- No third-party packages

## Installation

Clone the repository and enter the project directory:

```bash
git clone https://github.com/donaldiorwua/to-do-list-application.git
cd to-do-list-application
```

Python 3.13 is not required; any supported Python 3 installation should work.

## Running the Application

From the project root, run:

```bash
python main.py
```

The application displays a numbered menu:

```text
========== TODO LIST =========
1. Add Todo
2. View Todos
3. Complete Todo
4. Delete Todo
5. Edit Todo
6. Exit
Choose an option (1-6):
```

## Usage

### Add a task

Choose option `1`, then enter a task description:

```text
Choose an option (1-6): 1
Enter an item to a list: Submit the project report
```

New tasks use a `pending` status.

### View tasks

Choose option `2` to see all stored tasks:

```text
Todos:
Task_1. Submit the project report - pending
```

### Complete a task

Choose option `3`, then enter the task number:

```text
Choose an option (1-6): 3
Enter the task number you want to complete: 1
Task 1 marked as completed.
```

A task that is already completed cannot be marked as completed again.

### Edit a task

Choose option `5`, enter the task number, and provide a replacement description:

```text
Choose an option (1-6): 5
Enter the task number you want to edit: 1
Enter the new task description: Submit the revised project report
```

Editing preserves the task's existing status.

### Delete a task

Choose option `4`, then enter the task number:

```text
Choose an option (1-6): 4
Enter the task number you want to delete: 1
Task 1 deleted.
```

### Exit

Choose option `6` to close the application. Changes are also saved when the application exits.

## Data Storage

Tasks are stored in `todos.json` in the directory from which the application is run. The file is created automatically when needed.

The JSON structure uses task numbers as keys:

```json
{
  "Task_1": {
    "task": "Submit the project report",
    "status": "pending"
  },
  "Task_2": {
    "task": "Review pull requests",
    "status": "completed"
  }
}
```

Supported statuses are `pending` and `completed`.

> [!NOTE]
> Run the application from the project directory. `todos.json` is currently created relative to the current working directory, not explicitly relative to `main.py`.

## Project Structure

| File | Responsibility |
| --- | --- |
| `main.py` | Starts the application |
| `todolist.py` | Displays the menu and coordinates application operations |
| `addtodo.py` | Adds new tasks |
| `viewtask.py` | Displays tasks |
| `completetask.py` | Marks pending tasks as completed |
| `edit_todo.py` | Updates task descriptions |
| `deletetask.py` | Deletes tasks |
| `task_counter.py` | Determines the next available task number range |
| `storage.py` | Loads and saves tasks using JSON |

## Validation and Error Handling

The application:

- Rejects menu options outside the range `1`-`6`
- Rejects non-numeric task numbers
- Rejects task numbers that do not exist
- Rejects empty and whitespace-only task descriptions
- Loads an empty task list when `todos.json` does not exist
- Reports JSON loading errors and continues with an empty task list

## Development

Check the source files for syntax errors:

```bash
python -m compileall .
```

Run a basic smoke test from the project root:

```bash
python main.py
```

The repository does not currently include an automated test suite or third-party development dependencies.

## Contributing

Contributions are welcome. A focused pull request can follow this flow:

1. Fork the repository.
2. Create a feature or bug-fix branch.
3. Keep changes small and consistent with the existing module structure.
4. Validate the application with `python -m compileall .`.
5. Run the application and test the affected menu options.
6. Open a pull request with a concise summary and testing details.

## License

No license file is currently included in this repository. All rights remain with the project owner unless a license is added.