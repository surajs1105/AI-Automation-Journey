# DSA 4: Compare Linear Search and Binary Search complexities
#
# | Case    | Linear Search | Binary Search |
# |---------|---------------|---------------|
# | Best    | O(1)          | O(1)          |
# | Average | O(n)          | O(log n)      |
# | Worst   | O(n)          | O(log n)      |
# Binary search needs SORTED data; linear search works on any data.

import math


def linear_comparisons(n):                   # worst case: target is last (or absent)
    return n


def binary_comparisons(n):                   # worst case: floor(log2 n) + 1
    return math.floor(math.log2(n)) + 1


print(f"{'n':<12}{'linear (worst)':<17}{'binary (worst)':<17}")
for n in (10, 100, 1_000, 1_000_000, 1_000_000_000):
    print(f"{n:<12}{linear_comparisons(n):<17}{binary_comparisons(n):<17}")
