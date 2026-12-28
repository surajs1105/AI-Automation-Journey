from collections import deque

queue = deque()
for value in [10, 20, 30, 40, 50]:
    queue.append(value)
print("After insertion:", list(queue))
queue.popleft()
queue.popleft()
queue.append(60)
queue.append(70)
print("Final logical queue:", list(queue))  # [30, 40, 50, 60, 70]
