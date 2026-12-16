# Day 40 - GATE example: PUSH(5), PUSH(10), PUSH(15), POP(), PUSH(20), POP()
stack = []
operations = [("PUSH", 5), ("PUSH", 10), ("PUSH", 15), ("POP", None), ("PUSH", 20), ("POP", None)]

print(f"{'Operation':<12}Stack (bottom -> top)")
for op, value in operations:
    if op == "PUSH":
        stack.append(value)
        label = f"PUSH({value})"
    else:
        stack.pop()
        label = "POP()"
    print(f"{label:<12}{stack}")

print("Final stack:", stack)           # [5, 10]
