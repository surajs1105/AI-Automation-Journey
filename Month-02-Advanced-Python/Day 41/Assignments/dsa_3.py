# DSA 3: Evaluate the postfix expression  8 2 / 3 4 * +
#   8 2 /   -> 4
#   3 4 *   -> 12
#   4 12 +  -> 16
def evaluate_postfix(expression):
    stack = []
    print(f"{'Token':<7}{'Stack after'}")
    for token in expression.split():
        if token.isdigit():
            stack.append(int(token))
        else:
            b = stack.pop()
            a = stack.pop()
            stack.append({"+": a + b, "-": a - b, "*": a * b, "/": a / b}[token])
        print(f"{token:<7}{stack}")
    return stack[0]


print("\nResult:", evaluate_postfix("8 2 / 3 4 * +"))
