"""
stack.py

A generic Stack (LIFO - Last In, First Out) data structure.

Used in this project as an "undo history" for the Task Management
System: every add/remove action performed on the task list is pushed
onto the stack, and the most recent action can be popped off and
reversed when the user chooses to undo.
"""


class Stack:
    """A simple LIFO stack implemented on top of a Python list."""

    def __init__(self):
        self._items = []

    def push(self, item):
        """Add an item to the top of the stack."""
        self._items.append(item)

    def pop(self):
        """Remove and return the item at the top of the stack.

        Raises:
            IndexError: if the stack is empty.
        """
        if self.is_empty():
            raise IndexError("Cannot pop from an empty stack.")
        return self._items.pop()

    def peek(self):
        """Return the top item without removing it.

        Raises:
            IndexError: if the stack is empty.
        """
        if self.is_empty():
            raise IndexError("Cannot peek an empty stack.")
        return self._items[-1]

    def is_empty(self):
        """Return True if the stack has no items."""
        return len(self._items) == 0

    def size(self):
        """Return the number of items currently on the stack."""
        return len(self._items)

    def __str__(self):
        return f"Stack(top -> bottom): {list(reversed(self._items))}" 