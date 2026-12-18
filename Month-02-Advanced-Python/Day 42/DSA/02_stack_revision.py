# Day 42 - GATE revision: stack (LIFO)
stack = []
stack.append(4)          # PUSH
stack.append(7)
stack.pop()              # POP -> 7
stack.append(9)
print("Stack:", stack, "| top:", stack[-1])      # [4, 9] top 9

# Operation costs: push O(1) | pop O(1) | peek O(1) | search O(n)

# Applications in one place
def balanced(text):
    pairs, st = {")": "(", "]": "[", "}": "{"}, []
    for ch in text:
        if ch in "([{":
            st.append(ch)
        elif ch in pairs and (not st or st.pop() != pairs[ch]):
            return False
    return not st


print(balanced("{[()]}"), balanced("{[(])}"))
print("Reverse:", "".join(reversed(list("PYTHON"))))
