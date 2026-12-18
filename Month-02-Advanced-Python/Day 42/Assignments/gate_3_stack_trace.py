# GATE 3: PUSH(10) PUSH(20) PUSH(30) POP() PUSH(40) POP()  ->  final stack, bottom to top
stack = []
operations = [("PUSH", 10), ("PUSH", 20), ("PUSH", 30), ("POP", None), ("PUSH", 40), ("POP", None)]

print(f"{'Operation':<12}{'Removed':<9}Stack (bottom -> top)")
for op, value in operations:
    removed = ""
    if op == "PUSH":
        stack.append(value)
        label = f"PUSH({value})"
    else:
        removed = stack.pop()
        label = "POP()"
    print(f"{label:<12}{str(removed):<9}{stack}")

print("\nFinal stack (bottom to top):", stack)         # [10, 20]
