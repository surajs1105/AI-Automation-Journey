# Day 41 - GATE: infix -> postfix using a stack (operator precedence)
PRECEDENCE = {"+": 1, "-": 1, "*": 2, "/": 2, "^": 3}
RIGHT_ASSOCIATIVE = {"^"}


def infix_to_postfix(expression):
    output, stack = [], []
    for token in expression.replace(" ", ""):
        if token.isalnum():                          # operand goes straight to the output
            output.append(token)
        elif token == "(":
            stack.append(token)
        elif token == ")":
            while stack and stack[-1] != "(":
                output.append(stack.pop())
            stack.pop()                              # discard "("
        else:                                        # operator
            while (stack and stack[-1] != "("
                   and (PRECEDENCE[stack[-1]] > PRECEDENCE[token]
                        or (PRECEDENCE[stack[-1]] == PRECEDENCE[token]
                            and token not in RIGHT_ASSOCIATIVE))):
                output.append(stack.pop())
            stack.append(token)
    while stack:
        output.append(stack.pop())
    return "".join(output)


tests = [("A + B", "AB+"), ("A * B", "AB*"), ("A + B * C", "ABC*+"),
         ("(A + B) * C", "AB+C*"), ("A + B * C - D", "ABC*+D-")]
for infix, expected in tests:
    result = infix_to_postfix(infix)
    print(f"{infix:<16} -> {result:<9} {'OK' if result == expected else 'MISMATCH'}")
