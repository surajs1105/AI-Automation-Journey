# DSA 3: Trace the operations and write the final stack
#   PUSH(10) PUSH(20) POP() PUSH(30) PUSH(40) POP() PUSH(50)
stack = []
operations = [("PUSH", 10), ("PUSH", 20), ("POP", None), ("PUSH", 30),
              ("PUSH", 40), ("POP", None), ("PUSH", 50)]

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

print("\nFinal stack (bottom to top):", stack)    # [10, 30, 50]
print("Top element:", stack[-1])
