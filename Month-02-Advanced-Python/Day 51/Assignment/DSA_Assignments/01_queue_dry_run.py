from collections import deque

queue = deque()
for operation, value in [
    ("ENQUEUE", 10), ("ENQUEUE", 20), ("ENQUEUE", 30),
    ("DEQUEUE", None), ("ENQUEUE", 40), ("DEQUEUE", None),
    ("ENQUEUE", 50)
]:
    if operation == "ENQUEUE":
        queue.append(value)
    elif queue:
        queue.popleft()
print("Final queue:", list(queue))  # [30, 40, 50]
