# DSA 1: Two nested loops, each running n times
#   for i in range(n):
#       for j in range(n):
# n x n iterations -> O(n^2)
for n in (5, 10, 100, 1000):
    count = 0
    for i in range(n):
        for j in range(n):
            count += 1
    print(f"n = {n:<5} iterations = {count:<8} n^2 = {n * n}")
