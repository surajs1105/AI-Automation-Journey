# DSA 3: Time complexity of three nested loops, each running n times
#
#   for i in range(n):
#       for j in range(n):
#           for k in range(n):
#               ...
#
# n x n x n = n^3 iterations  ->  O(n^3)   (cubic)

for n in (5, 10, 20, 50):
    count = 0
    for i in range(n):
        for j in range(n):
            for k in range(n):
                count += 1
    print(f"n = {n:<3} iterations = {count:<7} n^3 = {n ** 3}")
