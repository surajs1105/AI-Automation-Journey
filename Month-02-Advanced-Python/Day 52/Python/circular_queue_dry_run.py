from collections import deque

queue = deque()
operations = [
    ("ENQUEUE", 10), ("ENQUEUE", 20), ("ENQUEUE", 30),
    ("ENQUEUE", 40), ("ENQUEUE", 50),
    ("DEQUEUE", None), ("DEQUEUE", None),
    ("ENQUEUE", 60), ("ENQUEUE", 70)
]
for operation, value in operations:
    if operation == "ENQUEUE":
        if len(queue) < 5:
            queue.append(value)
        else:
            print("Queue is Full")
    elif queue:
        queue.popleft()
    print(operation, value if value is not None else "", "->", list(queue))
print("Final logical queue:", list(queue))
