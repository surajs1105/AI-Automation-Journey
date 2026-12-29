from collections import deque

dq = deque()
dq.appendleft(10)
dq.append(20)
dq.appendleft(5)
print("After insertion:", list(dq))
print("Delete front:", dq.popleft())
print("Delete rear:", dq.pop())
print("Final deque:", list(dq))
