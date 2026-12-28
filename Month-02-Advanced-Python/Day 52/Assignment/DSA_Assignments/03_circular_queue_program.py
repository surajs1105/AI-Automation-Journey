class CircularQueue:
    def __init__(self, capacity):
        if capacity < 2:
            raise ValueError("Capacity must be at least 2.")
        self.capacity = capacity
        self.data = [None] * capacity
        self.front = self.rear = -1

    def enqueue(self, item):
        if (self.rear + 1) % self.capacity == self.front:
            return False
        if self.front == -1:
            self.front = 0
        self.rear = (self.rear + 1) % self.capacity
        self.data[self.rear] = item
        return True

    def dequeue(self):
        if self.front == -1:
            return None
        item = self.data[self.front]
        self.data[self.front] = None
        if self.front == self.rear:
            self.front = self.rear = -1
        else:
            self.front = (self.front + 1) % self.capacity
        return item

    def display(self):
        if self.front == -1:
            return []
        result, i = [], self.front
        while True:
            result.append(self.data[i])
            if i == self.rear:
                break
            i = (i + 1) % self.capacity
        return result


if __name__ == "__main__":
    q = CircularQueue(6)
    for n in [10, 20, 30, 40, 50]:
        q.enqueue(n)
    print("Queue:", q.display())
    print("Removed:", q.dequeue())
    print("Removed:", q.dequeue())
    q.enqueue(60)
    q.enqueue(70)
    print("Final queue:", q.display())
