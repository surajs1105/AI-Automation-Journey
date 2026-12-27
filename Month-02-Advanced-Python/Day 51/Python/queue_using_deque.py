from collections import deque

queue = deque()

def enqueue(value):
    queue.append(value)

def dequeue():
    if not queue:
        print("Queue is empty.")
        return None
    return queue.popleft()

def front():
    return queue[0] if queue else None

def display():
    print("Queue:", list(queue))

if __name__ == "__main__":
    enqueue(10)
    enqueue(20)
    enqueue(30)
    display()
    print("Removed:", dequeue())
    print("Front:", front())
    display()
