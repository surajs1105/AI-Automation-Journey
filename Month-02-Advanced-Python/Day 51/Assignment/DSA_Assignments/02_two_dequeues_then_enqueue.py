from collections import deque

queue = deque([5, 10, 15, 20])
queue.popleft()
queue.popleft()
queue.append(25)
print("Final queue:", list(queue))  # [15, 20, 25]
