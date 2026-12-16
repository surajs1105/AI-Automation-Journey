# Day 40 - Stack applications: parentheses matching, undo, browser back, call stack

# 1. Parentheses matching
def balanced(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack


for t in ("{[()]}", "([)]", "((", "a(b)c"):
    print(f"balanced({t!r}) ->", balanced(t))

# 2. Undo: each action is pushed; undo pops the most recent one
actions = []
for action in ("type A", "type B", "delete C"):
    actions.append(action)
print("Undo ->", actions.pop(), "| remaining:", actions)

# 3. Browser back button
history = []
for page in ("home", "courses", "python-day-40"):
    history.append(page)
history.pop()                                    # the current page
print("Back to:", history[-1])

# 4. Postfix expression evaluation:  "5 3 + 2 *" = (5 + 3) * 2 = 16
stack = []
for token in "5 3 + 2 *".split():
    if token.isdigit():
        stack.append(int(token))
    else:
        b, a = stack.pop(), stack.pop()
        stack.append({"+": a + b, "-": a - b, "*": a * b, "/": a / b}[token])
print("Postfix 5 3 + 2 * =", stack[0])
