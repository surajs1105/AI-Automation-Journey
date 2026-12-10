# Day 34 - GATE: two consecutive loops -> O(n), NOT O(n^2)
n = 10
count = 0
for i in range(n):
    print(i, end=" ")
    count += 1
print()
for j in range(n):
    print(j, end=" ")
    count += 1
print()
print("Total operations:", count, "= 2n -> O(n)")

print("\nCompare with nested loops:")
for n in (10, 100, 1000):
    consecutive = 2 * n
    nested = n * n
    print(f"n={n:<5} consecutive={consecutive:<6} nested={nested}")
