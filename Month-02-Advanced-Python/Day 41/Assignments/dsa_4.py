# DSA 4: Convert the infix expression  A + B * C - D  to postfix
#
# Rules: operands go straight to the output; for an operator, first pop operators of HIGHER or
# EQUAL precedence (left-to-right) from the stack, then push it; at the end pop everything.
#
#   Token  Output     Stack
#   A      A
#   +      A          +
#   B      AB         +
#   *      AB         + *          (* has higher precedence than +, so + stays)
#   C      ABC        + *
#   -      ABC*+      -            (pop * and +, both have precedence >= -, then push -)
#   D      ABC*+D     -
#   end    ABC*+D-
#
# Answer: ABC*+D-
PRECEDENCE = {"+": 1, "-": 1, "*": 2, "/": 2}


def infix_to_postfix(expression):
    output, stack = [], []
    print(f"{'Token':<7}{'Output':<10}Stack")
    for token in expression.replace(" ", ""):
        if token.isalpha():
            output.append(token)
        else:
            while stack and PRECEDENCE[stack[-1]] >= PRECEDENCE[token]:
                output.append(stack.pop())
            stack.append(token)
        print(f"{token:<7}{''.join(output):<10}{' '.join(stack)}")
    while stack:
        output.append(stack.pop())
    print(f"{'end':<7}{''.join(output):<10}")
    return "".join(output)


print("\nPostfix:", infix_to_postfix("A + B * C - D"))
