# Day 35 - GATE practice problem 1
#   for i in range(n):
#       j = 1
#       while j < n:
#           j = j * 2
# Outer loop: n times. Inner loop: ~log2(n) times. Total n log n -> O(n log n)
import math

print(f"{'n':<8}{'operations':<13}{'n*ceil(log2 n)'}")
for n in (8, 64, 100, 1024):
    count = 0
    for i in range(n):
        j = 1
        while j < n:
            j = j * 2
            count += 1
    print(f"{n:<8}{count:<13}{n * math.ceil(math.log2(n))}")
