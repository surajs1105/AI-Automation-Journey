from collections import deque

class Deque:
    def __init__(self):
        self.items = deque()

    def insert_front(self, value):
        self.items.appendleft(value)

    def insert_rear(self, value):
        self.items.append(value)

    def delete_front(self):
        return self.items.popleft() if self.items else None

    def delete_rear(self):
        return self.items.pop() if self.items else None

    def display(self):
        return list(self.items)

if __name__ == "__main__":
    d = Deque()
    d.insert_rear(10)
    d.insert_rear(20)
    d.insert_front(5)
    print("Deque:", d.display())
    print("Delete front:", d.delete_front())
    print("Delete rear:", d.delete_rear())
    print("Final:", d.display())
