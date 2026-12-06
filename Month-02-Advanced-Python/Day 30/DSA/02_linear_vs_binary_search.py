# Day 30 - GATE: Linear Search vs Binary Search (comparison counts)
import math

def linear_search(arr, target):
    comparisons = 0
    for i in range(len(arr)):
        comparisons += 1
        if arr[i] == target:
            return i, comparisons
    return -1, comparisons


def binary_search(arr, target):               # arr must be sorted
    low, high = 0, len(arr) - 1
    comparisons = 0
    while low <= high:
        mid = (low + high) // 2
        comparisons += 1
        if arr[mid] == target:
            return mid, comparisons
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1, comparisons


print(f"{'n':<10}{'linear (worst)':<17}{'binary (worst)':<17}{'floor(log2 n)+1'}")
for n in (10, 100, 1000, 10000):
    data = list(range(n))
    # worst case found by trying EVERY target (present ones and one absent value)
    lin = max(linear_search(data, t)[1] for t in list(data) + [-1])
    binary = max(binary_search(data, t)[1] for t in list(data) + [-1, n])
    print(f"{n:<10}{lin:<17}{binary:<17}{math.floor(math.log2(n)) + 1}")
