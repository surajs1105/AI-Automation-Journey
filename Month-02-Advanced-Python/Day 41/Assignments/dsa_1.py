# DSA 1: Reverse a string using a stack
def reverse_string(text):
    stack = []
    for ch in text:
        stack.append(ch)
    result = ""
    while stack:
        result += stack.pop()
    return result


for word in ("PYTHON", "ASCEND 365", "madam", ""):
    print(f"{word!r:14} -> {reverse_string(word)!r}")
