# DSA 2: Queue using a Python class (FIFO)
# deque gives O(1) at both ends. (list.pop(0) would be O(n).)
from collections import deque


class Queue:
    def __init__(self):
        self.items = deque()

    def enqueue(self, item):       # add at the rear, O(1)
        self.items.append(item)

    def dequeue(self):             # remove from the front, O(1)
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self.items.popleft()

    def front(self):
        if self.is_empty():
            raise IndexError("front of empty queue")
        return self.items[0]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def __str__(self):
        return f"Queue(front -> rear): {list(self.items)}"


q = Queue()
q.enqueue("Amit")
q.enqueue("Rahul")
q.enqueue("Sneha")
print(q)
print("Front:", q.front())
print("Dequeue:", q.dequeue())      # Amit (first in, first out)
print(q, "| size =", q.size())
q.dequeue()
q.dequeue()
print("Empty?", q.is_empty())
try:
    q.dequeue()
except IndexError as e:
    print("Error:", e)
