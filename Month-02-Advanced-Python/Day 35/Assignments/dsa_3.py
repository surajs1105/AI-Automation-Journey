# DSA 3: Difference between Merge Sort and Quick Sort
#
# | Feature          | Merge Sort                       | Quick Sort                         |
# |------------------|----------------------------------|------------------------------------|
# | Idea             | Split in halves, sort, MERGE     | Pick a pivot, PARTITION, recurse   |
# | Where work is    | In the merge step                | In the partition step              |
# | Best / average   | O(n log n)                       | O(n log n)                         |
# | Worst case       | O(n log n) (always)              | O(n^2) (bad pivots, e.g. sorted)   |
# | Extra space      | O(n)                             | O(log n) (in-place version)        |
# | Stable?          | Yes                              | No (usual in-place version)        |
# | Practical speed  | Predictable                      | Often faster (cache friendly)      |

import random


def merge_sort(arr):
    comps = 0

    def sort(x):
        nonlocal comps
        if len(x) <= 1:
            return x
        mid = len(x) // 2
        l, r = sort(x[:mid]), sort(x[mid:])
        out, i, j = [], 0, 0
        while i < len(l) and j < len(r):
            comps += 1
            if l[i] <= r[j]:
                out.append(l[i]); i += 1
            else:
                out.append(r[j]); j += 1
        return out + l[i:] + r[j:]

    return sort(arr), comps


def quick_sort(arr):                     # first element as pivot
    comps = 0

    def sort(x):
        nonlocal comps
        if len(x) <= 1:
            return x
        pivot, rest = x[0], x[1:]
        comps += len(rest)
        return sort([v for v in rest if v < pivot]) + [pivot] + sort([v for v in rest if v >= pivot])

    return sort(arr), comps


n = 300
random_data = random.sample(range(n), n)
sorted_data = list(range(n))

print(f"n = {n}: comparisons")
print(f"{'input':<16}{'merge sort':<13}{'quick sort'}")
for label, data in (("random", random_data), ("already sorted", sorted_data)):
    m, mc = merge_sort(data)
    q, qc = quick_sort(data)
    assert m == q == sorted(data)
    print(f"{label:<16}{mc:<13}{qc}")
