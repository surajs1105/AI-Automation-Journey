# GATE 4: Evaluate the postfix expression  5 2 3 * +
#   2 * 3 = 6, then 5 + 6 = 11
def evaluate_postfix(expression):
    stack = []
    print(f"{'Token':<7}{'Action':<30}Stack")
    for token in expression.split():
        if token.isdigit():
            stack.append(int(token))
            action = f"Push {token}"
        else:
            b = stack.pop()
            a = stack.pop()
            result = {"+": a + b, "-": a - b, "*": a * b, "/": a / b}[token]
            stack.append(result)
            action = f"Pop {b}, {a}; push {a} {token} {b} = {result}"
        print(f"{token:<7}{action:<30}{stack}")
    return stack[0]


print("\nAnswer:", evaluate_postfix("5 2 3 * +"))
