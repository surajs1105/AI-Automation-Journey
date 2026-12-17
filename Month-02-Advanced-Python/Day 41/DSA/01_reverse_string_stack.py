# Day 41 - GATE: reverse a string with a stack
text = "PYTHON"
stack = []

for char in text:
    stack.append(char)

reversed_text = ""
while stack:
    reversed_text += stack.pop()

print(reversed_text)            # NOHTYP
