# DSA 4: Why do function calls and recursion use a stack?
#
# When a function is called, Python must remember where to return to and keep that call's own
# local variables. A function called inside another function must finish FIRST, and then control
# returns to the caller: the most recent call finishes first = LIFO.  So each call pushes a
# "stack frame" (arguments, local variables, return address) and each return pops it.
#
# Example: factorial(4) -> factorial(3) -> factorial(2) -> factorial(1)
#   calls push frames:    f(4), f(3), f(2), f(1)   (f(1) is on top)
#   returns pop them:     f(1) returns 1, f(2) returns 2, f(3) returns 6, f(4) returns 24

call_stack = []


def factorial(n):
    call_stack.append(f"factorial({n})")
    print("  stack (bottom -> top):", call_stack)
    if n <= 1:
        result = 1
    else:
        result = n * factorial(n - 1)
    print(f"  returning {result} from factorial({n}); popping it")
    call_stack.pop()
    return result


print("factorial(4) =", factorial(4))
print("Stack after all returns:", call_stack)

# Too many nested calls overflow the stack:
import sys


def infinite(n):
    return infinite(n + 1)


try:
    infinite(0)
except RecursionError as e:
    print("\nRecursionError (stack overflow) at the limit of", sys.getrecursionlimit(), "frames:", e)
