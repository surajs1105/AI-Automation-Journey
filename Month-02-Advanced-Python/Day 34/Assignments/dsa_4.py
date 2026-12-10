# DSA 4: Two consecutive loops, each running n times
#
#   for i in range(n): ...      # n operations
#   for j in range(n): ...      # n operations
#
# Total = n + n = 2n; Big-O drops constants -> O(n)   (NOT O(n^2): loops are not nested)

for n in (10, 100, 1000, 10000):
    count = 0
    for i in range(n):
        count += 1
    for j in range(n):
        count += 1
    print(f"n = {n:<6} operations = {count:<6} (= 2n)  -> O(n)")
