# DSA 1: Stack using a Python list with push(), pop() and peek() functions
stack = []


def push(item):
    stack.append(item)


def pop():
    if is_empty():
        print("Stack Underflow: cannot pop from an empty stack")
        return None
    return stack.pop()


def peek():
    if is_empty():
        print("Stack is empty")
        return None
    return stack[-1]


def is_empty():
    return len(stack) == 0


push(10)
push(20)
push(30)
print("Stack:", stack)
print("Peek :", peek())
print("Pop  :", pop())
print("Stack:", stack)
pop()
pop()
pop()                       # underflow handled safely
print("Peek on empty:", peek())
