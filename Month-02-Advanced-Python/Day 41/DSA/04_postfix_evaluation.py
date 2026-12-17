# Day 41 - GATE: evaluate a postfix expression with a stack (shows each step)
def evaluate_postfix(expression, show=True):
    stack = []
    if show:
        print(f"{'Token':<7}{'Action':<36}Stack")
    for token in expression.split():
        if token.isdigit():
            stack.append(int(token))
            action = f"Push {token}"
        else:
            b = stack.pop()                 # popped FIRST = right operand
            a = stack.pop()                 # popped SECOND = left operand
            result = {"+": a + b, "-": a - b, "*": a * b, "/": a / b}[token]
            stack.append(result)
            action = f"Pop {b} and {a}; push {a} {token} {b} = {result:g}"
        if show:
            print(f"{token:<7}{action:<36}{stack}")
    return stack[0]


print("Result:", evaluate_postfix("5 3 + 2 *"))          # 16
print()
print("Result:", evaluate_postfix("4 2 + 3 *", show=False))   # 18 (the Day 41 quiz Q6)
print("Order matters: '8 2 -' =", evaluate_postfix("8 2 -", show=False), "(a - b, not b - a)")
