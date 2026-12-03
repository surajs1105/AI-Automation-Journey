# DSA 1: Stack using a Python class (LIFO)
class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self.items[-1]

    def is_empty(self):
        return not self.items

    def size(self):
        return len(self.items)

    def __str__(self):
        return f"Stack(bottom -> top): {self.items}"


s = Stack()
for x in (10, 20, 30):
    s.push(x)
print(s)
print("Pop :", s.pop())
print("Peek:", s.peek())
print(s, "| size =", s.size())

# Practical use: balanced brackets
def balanced(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    st = Stack()
    for ch in text:
        if ch in "([{":
            st.push(ch)
        elif ch in pairs:
            if st.is_empty() or st.pop() != pairs[ch]:
                return False
    return st.is_empty()

for t in ("{[()]}", "{[(])}", "((("):
    print(t, "->", balanced(t))
