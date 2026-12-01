# DSA 1: Stack using a Python class (LIFO)
class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):          # O(1) amortized
        self.items.append(item)

    def pop(self):                 # O(1)
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self.items.pop()

    def peek(self):                # O(1)
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def __str__(self):
        return f"Stack(bottom -> top): {self.items}"


s = Stack()
s.push(10)
s.push(20)
s.push(30)
print(s)
print("Peek:", s.peek())
print("Pop :", s.pop())
print(s, "| size =", s.size())
s.pop()
s.pop()
print("Empty?", s.is_empty())
try:
    s.pop()
except IndexError as e:
    print("Error:", e)
