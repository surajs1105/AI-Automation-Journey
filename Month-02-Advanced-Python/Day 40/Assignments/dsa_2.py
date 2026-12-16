# DSA 2: Reverse a string using a stack (push every character, then pop them all)
def reverse_string(text):
    stack = []
    for ch in text:
        stack.append(ch)                 # push in order
    reversed_chars = []
    while stack:
        reversed_chars.append(stack.pop())   # pop gives the LAST character first
    return "".join(reversed_chars)


for word in ("ASCEND", "Python", "madam", "", "a b c"):
    print(f"{word!r:10} -> {reverse_string(word)!r}")
# Time O(n), extra space O(n)
