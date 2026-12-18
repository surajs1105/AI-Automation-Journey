# Day 42 - GATE revision: postfix evaluation (pop RIGHT operand first, then LEFT)
def evaluate_postfix(expression):
    stack = []
    print(f"  {'Token':<7}Stack")
    for token in expression.split():
        if token.isdigit():
            stack.append(int(token))
        else:
            b = stack.pop()
            a = stack.pop()
            stack.append({"+": a + b, "-": a - b, "*": a * b, "/": a / b}[token])
        print(f"  {token:<7}{stack}")
    return stack[0]


print("6 2 / 3 +  ->", evaluate_postfix("6 2 / 3 +"))
print()
print("5 2 3 * +  ->", evaluate_postfix("5 2 3 * +"))
