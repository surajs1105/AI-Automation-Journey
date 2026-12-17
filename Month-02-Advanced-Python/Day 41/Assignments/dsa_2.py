# DSA 2: Is the expression {[()]} balanced?
def is_balanced(expression):
    stack = []
    pairs = {")": "(", "}": "{", "]": "["}
    for ch in expression:
        if ch in "({[":
            stack.append(ch)
        elif ch in ")}]":
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack


print("{[()]} ->", is_balanced("{[()]}"))        # True

# Trace of {[()]}
stack = []
for ch in "{[()]}":
    if ch in "({[":
        stack.append(ch)
        print(f"push {ch}   stack = {stack}")
    else:
        top = stack.pop()
        print(f"{ch} matches {top} -> pop   stack = {stack}")
print("Stack empty at the end -> balanced")
