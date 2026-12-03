# DSA 2: Queue using a Python class (FIFO)
from collections import deque


class Queue:
    def __init__(self):
        self.items = deque()

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self.items.popleft()

    def front(self):
        if self.is_empty():
            raise IndexError("front of empty queue")
        return self.items[0]

    def is_empty(self):
        return not self.items

    def size(self):
        return len(self.items)

    def __str__(self):
        return f"Queue(front -> rear): {list(self.items)}"


q = Queue()
for name in ("Amit", "Rahul", "Sneha"):
    q.enqueue(name)
print(q)
print("Dequeue:", q.dequeue())
print("Front  :", q.front())
print(q, "| size =", q.size())

# Practical use: serve a printer queue
jobs = Queue()
for job in ("report.pdf", "notes.txt", "photo.png"):
    jobs.enqueue(job)
while not jobs.is_empty():
    print("Printing", jobs.dequeue())
