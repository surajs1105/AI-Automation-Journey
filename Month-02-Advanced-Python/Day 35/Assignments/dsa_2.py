# DSA 2: A loop where the variable doubles each iteration
#   i = 1
#   while i < n:
#       i = i * 2
# i = 1, 2, 4, 8, ... 2^k; stops when 2^k >= n, i.e. k = log2(n)  -> O(log n)
import math

for n in (8, 100, 1024, 1_000_000):
    i, count = 1, 0
    while i < n:
        i = i * 2
        count += 1
    print(f"n = {n:<9,} iterations = {count:<3} ceil(log2 n) = {math.ceil(math.log2(n))}")
