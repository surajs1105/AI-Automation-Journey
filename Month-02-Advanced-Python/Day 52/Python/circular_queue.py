"""Fixed-array circular queue. One slot is reserved to distinguish full from empty."""

class CircularQueue:
    def __init__(self, size):
        if size < 2:
            raise ValueError("Size must be at least 2.")
        self.size = size
        self.queue = [None] * size
        self.front = self.rear = -1

    def is_empty(self):
        return self.front == -1

    def is_full(self):
        return (self.rear + 1) % self.size == self.front

    def enqueue(self, value):
        if self.is_full():
            print("Queue is Full")
            return False
        if self.is_empty():
            self.front = 0
        self.rear = (self.rear + 1) % self.size
        self.queue[self.rear] = value
        return True

    def dequeue(self):
        if self.is_empty():
            print("Queue is Empty")
            return None
        value = self.queue[self.front]
        self.queue[self.front] = None
        if self.front == self.rear:
            self.front = self.rear = -1
        else:
            self.front = (self.front + 1) % self.size
        return value

    def peek(self):
        return None if self.is_empty() else self.queue[self.front]

    def display(self):
        if self.is_empty():
            print("Queue is Empty")
            return []
        result, i = [], self.front
        while True:
            result.append(self.queue[i])
            if i == self.rear:
                break
            i = (i + 1) % self.size
        print("Logical queue:", result)
        print("Array:", self.queue)
        return result


if __name__ == "__main__":
    q = CircularQueue(6)  # 6 slots, maximum 5 elements
    for value in [10, 20, 30, 40, 50]:
        q.enqueue(value)
    q.display()
    print("Removed:", q.dequeue())
    print("Removed:", q.dequeue())
    q.enqueue(60)
    q.enqueue(70)
    q.display()  # [30, 40, 50, 60, 70]
