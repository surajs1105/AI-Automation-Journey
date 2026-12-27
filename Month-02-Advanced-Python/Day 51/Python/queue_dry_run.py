from collections import deque

queue = deque()
operations = [
    ("ENQUEUE", 10), ("ENQUEUE", 20), ("ENQUEUE", 30),
    ("DEQUEUE", None), ("ENQUEUE", 40), ("DEQUEUE", None),
    ("ENQUEUE", 50)
]
for operation, value in operations:
    if operation == "ENQUEUE":
        queue.append(value)
    elif queue:
        queue.popleft()
    print(operation, value if value is not None else "", "->", list(queue))
print("Final queue:", list(queue))  # [30, 40, 50]
