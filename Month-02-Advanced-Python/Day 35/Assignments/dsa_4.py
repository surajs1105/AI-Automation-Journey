# DSA 4: Worst-case time complexity of Binary Search
#
# Answer: O(log n).
# Each comparison halves the remaining range: n -> n/2 -> n/4 -> ... -> 1.
# Maximum comparisons = floor(log2 n) + 1   (e.g. n = 100 -> 7).
import math


def worst_case_comparisons(n):
    arr = list(range(n))
    worst = 0
    for target in arr + [-1, n]:                # every present target + two absent ones
        low, high, c = 0, n - 1, 0
        while low <= high:
            mid = (low + high) // 2
            c += 1
            if arr[mid] == target:
                break
            elif arr[mid] < target:
                low = mid + 1
            else:
                high = mid - 1
        worst = max(worst, c)
    return worst


print(f"{'n':<8}{'measured worst':<17}{'floor(log2 n)+1'}")
for n in (7, 15, 100, 1000, 5000):
    print(f"{n:<8}{worst_case_comparisons(n):<17}{math.floor(math.log2(n)) + 1}")
