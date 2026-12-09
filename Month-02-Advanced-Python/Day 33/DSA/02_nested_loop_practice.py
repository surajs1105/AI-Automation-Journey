# Day 33 - Practice problem: find the complexity
n = 5
count = 0
for i in range(n):
    for j in range(n):
        print(i, j)
        count += 1

print("Iterations:", count, "= n x n =", n * n, "-> O(n^2)")
