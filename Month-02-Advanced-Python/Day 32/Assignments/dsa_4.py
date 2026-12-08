# DSA 4: Time complexity of two consecutive loops, each running n times
#
#   for i in range(n): print(i)     # n operations
#   for j in range(n): print(j)     # n operations
#
# Total = n + n = 2n.  Big-O ignores constant factors, so the complexity is O(n).
# Consecutive loops ADD; nested loops MULTIPLY (n * n = n^2 -> O(n^2)).

for n in (10, 100, 1000, 10000):
    count = 0
    for i in range(n):
        count += 1
    for j in range(n):
        count += 1
    print(f"n = {n:<6} operations = {count:<6} (2n = {2 * n})  -> O(n)")
