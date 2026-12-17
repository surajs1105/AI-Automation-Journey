# Day 41 - GATE: balanced parentheses with a stack, O(n)
def is_balanced(expression):
    stack = []
    pairs = {
        ")": "(",
        "}": "{",
        "]": "["
    }

    for char in expression:
        if char in "({[":
            stack.append(char)
        elif char in ")}]":
            if not stack:
                return False
            if stack.pop() != pairs[char]:
                return False

    return len(stack) == 0


print(is_balanced("{[()]}"))
print(is_balanced("{[(])}"))

for expr in ("((()))", "(()", ")(", "", "a + (b * c)"):
    print(f"{expr!r:15} -> {is_balanced(expr)}")
