from collections import deque

d = deque()
d.appendleft(10)
d.append(20)
d.appendleft(5)
print("Deque:", list(d))
print("Delete front:", d.popleft())
print("Delete rear:", d.pop())
print("Final:", list(d))
