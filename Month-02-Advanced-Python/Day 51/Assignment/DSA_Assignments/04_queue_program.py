from collections import deque

queue = deque()

def enqueue(value):
    queue.append(value)

def dequeue():
    return queue.popleft() if queue else "Queue Underflow"

def front():
    return queue[0] if queue else "Queue is empty"

def display():
    return list(queue)

if __name__ == "__main__":
    enqueue(10)
    enqueue(20)
    enqueue(30)
    print("Queue:", display())
    print("Removed:", dequeue())
    print("Front:", front())
    print("Updated queue:", display())
