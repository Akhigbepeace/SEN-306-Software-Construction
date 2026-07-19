# SEN 306 - Software Construction

Tutor-Marked Assessment: **Task Management System** - a modular Python
application integrating a Stack, a Queue, and a Singly Linked List.

## Project Structure

```
.
├── stack.py            # Stack (LIFO) - undo history
├── queue_structure.py   # Queue (FIFO) - task processing queue
├── linked_list.py       # Singly Linked List - active task list
├── main.py              # TaskManager - wires the three structures together
└── Report.docx          # Project report (task summary, usage, principles)
```

## How It Works

The `TaskManager` class in `main.py` coordinates three independent data
structures to manage tasks:

| Data Structure | File | Role |
|---|---|---|
| Singly Linked List | `linked_list.py` | Holds the full, ordered list of active tasks (insert, delete, search, traverse) |
| Queue | `queue_structure.py` | Holds tasks waiting to be processed, strictly in the order they were submitted (FIFO) |
| Stack | `stack.py` | Records every add/remove action so the most recent one can be undone (LIFO) |

Each data structure module is fully independent - none of them import or
reference each other. `main.py` is the only place they are combined.

## Running the Demo

```bash
python main.py
```

The demo:
1. Adds three tasks (added to the linked list, queued for processing, and logged on the undo stack).
2. Processes tasks from the queue in FIFO order.
3. Removes a task from the active list.
4. Undoes the last two actions (the removal, then an earlier add) using the undo stack.
5. Attempts to remove a task that doesn't exist, to show graceful error handling.

## Software Construction Principles Applied

- **Modular design** - each data structure lives in its own file and is imported where needed.
- **High cohesion** - every method does exactly one thing (e.g. `push()` only pushes).
- **Low coupling** - `stack.py`, `queue_structure.py`, and `linked_list.py` have zero dependencies on each other.
- **Clear naming** - PascalCase for classes, descriptive snake_case for methods/variables.
- **Readability** - docstrings on every class/method, consistent indentation, and explicit error handling for empty-structure operations.

Full details are in `Report.docx`.

## Author

Submitted as part of MIVA Open University - SEN 306 Tutor-Marked Assessment.
