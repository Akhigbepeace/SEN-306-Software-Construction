"""
linked_list.py

A singly linked list data structure, made up of Node objects that each
point to the next node in the sequence.

Used in this project to hold the full, ordered set of active tasks in
the Task Management System, supporting insertion at the end, deletion
by value, searching, and traversal/display of all current tasks.
"""


class Node:
    """A single node in a singly linked list."""

    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    """A singly linked list of task records."""

    def __init__(self):
        self.head = None
        self._size = 0

    def insert_at_end(self, data):
        """Append a new node containing 'data' to the end of the list."""
        new_node = Node(data)
        self._size += 1

        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def delete(self, data):
        """Delete the first node whose data equals 'data'.

        Returns:
            bool: True if a node was found and deleted, False otherwise.
        """
        current = self.head
        previous = None

        while current is not None:
            if current.data == data:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                self._size -= 1
                return True
            previous = current
            current = current.next

        return False

    def search(self, data):
        """Return True if a node with the given data exists in the list."""
        current = self.head
        while current is not None:
            if current.data == data:
                return True
            current = current.next
        return False

    def traverse(self):
        """Return a list of all data items, in order, from head to tail."""
        items = []
        current = self.head
        while current is not None:
            items.append(current.data)
            current = current.next
        return items

    def size(self):
        """Return the number of nodes currently in the list."""
        return self._size

    def __str__(self):
        return f"LinkedList(head -> tail): {self.traverse()}"