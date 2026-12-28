class CircularQueue:
    def __init__(self, size):
        if size < 2:
            raise ValueError("Size must be at least 2.")
        self.size = size
        self.items = [None] * size
        self.front = self.rear = -1

    def enqueue(self, value):
        if (self.rear + 1) % self.size == self.front:
            print("Queue is Full")
            return
        if self.front == -1:
            self.front = 0
        self.rear = (self.rear + 1) % self.size
        self.items[self.rear] = value
        print("Inserted:", value)

    def dequeue(self):
        if self.front == -1:
            print("Queue is Empty")
            return
        value = self.items[self.front]
        self.items[self.front] = None
        if self.front == self.rear:
            self.front = self.rear = -1
        else:
            self.front = (self.front + 1) % self.size
        print("Removed:", value)

    def display(self):
        if self.front == -1:
            print("Queue is Empty")
            return
        values, i = [], self.front
        while True:
            values.append(self.items[i])
            if i == self.rear:
                break
            i = (i + 1) % self.size
        print("Queue:", values)


if __name__ == "__main__":
    cq = CircularQueue(6)
    while True:
        print("\n1.Enqueue  2.Dequeue  3.Display  4.Exit")
        choice = input("Choice: ")
        if choice == "1":
            cq.enqueue(input("Value: "))
        elif choice == "2":
            cq.dequeue()
        elif choice == "3":
            cq.display()
        elif choice == "4":
            break
        else:
            print("Invalid choice.")
