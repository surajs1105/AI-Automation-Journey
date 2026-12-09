# Day 33 - Sorting revision: bubble, selection, insertion, merge, quick (comparison counts)
import random
import sys

sys.setrecursionlimit(10000)


def bubble(a):
    a, c = a[:], 0
    for i in range(len(a)):
        for j in range(len(a) - i - 1):
            c += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a, c


def selection(a):
    a, c = a[:], 0
    for i in range(len(a)):
        m = i
        for j in range(i + 1, len(a)):
            c += 1
            if a[j] < a[m]:
                m = j
        a[i], a[m] = a[m], a[i]
    return a, c


def insertion(a):
    a, c = a[:], 0
    for i in range(1, len(a)):
        key, j = a[i], i - 1
        while j >= 0:
            c += 1
            if a[j] > key:
                a[j + 1] = a[j]
                j -= 1
            else:
                break
        a[j + 1] = key
    return a, c


def merge_sort(a):
    c = 0

    def sort(x):
        nonlocal c
        if len(x) <= 1:
            return x
        mid = len(x) // 2
        l, r = sort(x[:mid]), sort(x[mid:])
        out, i, j = [], 0, 0
        while i < len(l) and j < len(r):
            c += 1
            if l[i] <= r[j]:
                out.append(l[i]); i += 1
            else:
                out.append(r[j]); j += 1
        return out + l[i:] + r[j:]

    return sort(a), c


def quick_sort(a):
    """Quick sort with the FIRST element as pivot (worst case on sorted input)."""
    c = 0

    def sort(x):
        nonlocal c
        if len(x) <= 1:
            return x
        pivot, rest = x[0], x[1:]
        c += len(rest)
        return sort([v for v in rest if v < pivot]) + [pivot] + sort([v for v in rest if v >= pivot])

    return sort(a), c


n = 300
random_data = random.sample(range(n), n)
sorted_data = list(range(n))

algos = [("Bubble", bubble), ("Selection", selection), ("Insertion", insertion),
         ("Merge", merge_sort), ("Quick (1st pivot)", quick_sort)]

print(f"n = {n}: comparisons")
print(f"{'algorithm':<20}{'random input':<15}{'already sorted'}")
for name, fn in algos:
    r, rc = fn(random_data)
    s, sc = fn(sorted_data)
    assert r == sorted(random_data) and s == sorted_data
    print(f"{name:<20}{rc:<15}{sc}")

print("\nQuick sort: ~n log n on random input, but n^2/2 on sorted input (worst case O(n^2)).")
