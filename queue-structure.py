"""
queue_structure.py

A generic Queue (FIFO - First In, First Out) data structure.

Named 'queue_structure.py' (rather than 'queue.py') to avoid shadowing
Python's built-in 'queue' standard library module.

Used in this project as the "task execution queue" for the Task
Management System: tasks are enqueued in the order they are submitted
for processing, and are dequeued and processed one at a time, in the
same order they arrived.
"""

from collections import deque


class Queue:
    """A simple FIFO queue implemented on top of collections.deque
    for O(1) enqueue and dequeue operations."""

    def __init__(self):
        self._items = deque()

    def enqueue(self, item):
        """Add an item to the back of the queue."""
        self._items.append(item)

    def dequeue(self):
        """Remove and return the item at the front of the queue.

        Raises:
            IndexError: if the queue is empty.
        """
        if self.is_empty():
            raise IndexError("Cannot dequeue from an empty queue.")
        return self._items.popleft()

    def front(self):
        """Return the item at the front of the queue without removing it.

        Raises:
            IndexError: if the queue is empty.
        """
        if self.is_empty():
            raise IndexError("Cannot peek an empty queue.")
        return self._items[0]

    def is_empty(self):
        """Return True if the queue has no items."""
        return len(self._items) == 0

    def size(self):
        """Return the number of items currently in the queue."""
        return len(self._items)

    def __str__(self):
        return f"Queue(front -> back): {list(self._items)}"