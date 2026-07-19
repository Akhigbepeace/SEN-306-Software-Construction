"""
main.py

Task Management System
-----------------------
A small, real-life application that demonstrates three core data
structures working together:

    - LinkedList : holds the full, ordered set of active tasks.
    - Queue      : holds tasks waiting to be processed, in the order
                   they were submitted (FIFO task execution).
    - Stack      : records every add/remove action so the most recent
                   one can be undone (LIFO undo history).

Each data structure is implemented in its own module (linked_list.py,
queue_structure.py, stack.py) and knows nothing about the others -
this file is the only place that wires them together, keeping
coupling between the data-structure modules at zero.
"""

from linked_list import LinkedList
from queue_structure import Queue
from stack import Stack


class TaskManager:
    """Coordinates the LinkedList, Queue, and Stack to manage tasks.

    This class has a single, clear responsibility: orchestrate the
    three data structures to provide add/remove/process/undo
    behaviour for a simple task management workflow.
    """

    def __init__(self):
        self.active_tasks = LinkedList()   # ordered record of all active tasks
        self.processing_queue = Queue()    # tasks waiting to be executed
        self.undo_stack = Stack()          # history of actions for undo

    def add_task(self, task_name):
        """Add a new task: insert it into the active task list, queue it
        for processing, and record the action for undo."""
        self.active_tasks.insert_at_end(task_name)
        self.processing_queue.enqueue(task_name)
        self.undo_stack.push(("add", task_name))
        print(f"[ADD]     '{task_name}' added to task list and queued for processing.")

    def remove_task(self, task_name):
        """Remove an existing task from the active task list and record
        the action for undo. Returns True if the task existed."""
        removed = self.active_tasks.delete(task_name)
        if removed:
            self.undo_stack.push(("remove", task_name))
            print(f"[REMOVE]  '{task_name}' removed from task list.")
        else:
            print(f"[REMOVE]  '{task_name}' was not found in the task list.")
        return removed

    def process_next_task(self):
        """Dequeue and 'execute' the next task waiting in the processing
        queue (first-in, first-out order)."""
        if self.processing_queue.is_empty():
            print("[PROCESS] No tasks waiting in the queue.")
            return None

        task_name = self.processing_queue.dequeue()
        print(f"[PROCESS] Processing task: '{task_name}'")
        return task_name

    def undo_last_action(self):
        """Reverse the most recent add/remove action using the undo stack."""
        if self.undo_stack.is_empty():
            print("[UNDO]    Nothing to undo.")
            return

        action, task_name = self.undo_stack.pop()

        if action == "add":
            # Reversing an "add" means removing the task again.
            self.active_tasks.delete(task_name)
            print(f"[UNDO]    Reversed ADD of '{task_name}' (task removed).")
        elif action == "remove":
            # Reversing a "remove" means re-adding the task.
            self.active_tasks.insert_at_end(task_name)
            print(f"[UNDO]    Reversed REMOVE of '{task_name}' (task restored).")

    def show_status(self):
        """Display the current state of all three data structures."""
        print(f"          Active tasks : {self.active_tasks}")
        print(f"          Task queue   : {self.processing_queue}")
        print(f"          Undo history : {self.undo_stack}")


def run_demo():
    """Demonstrate the Task Management System in action."""
    manager = TaskManager()

    print("=== Adding tasks ===")
    manager.add_task("Write project report")
    manager.add_task("Fix login bug")
    manager.add_task("Review pull request")
    manager.show_status()

    print("\n=== Processing tasks from the queue (FIFO) ===")
    manager.process_next_task()
    manager.process_next_task()
    manager.show_status()

    print("\n=== Removing a task ===")
    manager.remove_task("Review pull request")
    manager.show_status()

    print("\n=== Undoing the last action (the removal) ===")
    manager.undo_last_action()
    manager.show_status()

    print("\n=== Undoing again (an earlier 'add') ===")
    manager.undo_last_action()
    manager.show_status()

    print("\n=== Attempting to remove a task that does not exist ===")
    manager.remove_task("Nonexistent Task")


if __name__ == "__main__":
    run_demo()