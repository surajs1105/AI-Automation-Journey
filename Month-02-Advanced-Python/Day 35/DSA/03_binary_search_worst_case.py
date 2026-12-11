# Day 35 - GATE practice problem 2
# 100 sorted elements: worst-case comparisons for binary search = ceil(log2(100 + 1)) = 7
import math


def binary_search_count(arr, target):
    low, high, comparisons = 0, len(arr) - 1, 0
    while low <= high:
        mid = (low + high) // 2
        comparisons += 1
        if arr[mid] == target:
            return comparisons
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return comparisons


arr = list(range(100))
worst = max(binary_search_count(arr, t) for t in list(arr) + [-1, 1000, 50.5])
print("Formula  : ceil(log2(101)) =", math.ceil(math.log2(101)))
print("Measured : worst case over every possible target =", worst)
