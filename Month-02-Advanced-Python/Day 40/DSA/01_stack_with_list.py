# Day 40 - GATE: stack (LIFO) using a Python list
stack = []

# PUSH
stack.append(10)
stack.append(20)
stack.append(30)
print("Stack:", stack)

# PEEK
print("Top:", stack[-1])

# POP
removed = stack.pop()
print("Removed:", removed)
print("Updated Stack:", stack)

# Always check for an empty stack first
empty = []
if not empty:
    print("Stack is empty: pop() would raise IndexError")
try:
    empty.pop()
except IndexError as e:
    print("IndexError:", e)
