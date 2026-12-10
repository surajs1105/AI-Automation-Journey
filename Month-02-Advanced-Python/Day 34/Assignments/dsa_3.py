# DSA 3: Why is Binary Search faster than Linear Search for large sorted datasets?
#
# Linear search may check EVERY element: up to n comparisons -> O(n).
# Binary search throws away HALF of the remaining elements each comparison, so the number
# of comparisons grows only with log2(n) -> O(log n).
#
# Doubling the data adds just ONE extra comparison for binary search, but doubles the work
# for linear search.  Binary search needs sorted data and O(1) index access.

import math

print(f"{'n':<16}{'linear (worst)':<18}{'binary (worst)'}")
for n in (10, 1_000, 1_000_000, 1_000_000_000):
    print(f"{n:<16,}{n:<18,}{math.floor(math.log2(n)) + 1}")
