# Day 32 - Sorting complexity revision, shown with comparison counts
import random


def bubble(arr):
    arr, c = arr[:], 0
    for i in range(len(arr)):
        swapped = False
        for j in range(len(arr) - i - 1):
            c += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return c


def selection(arr):
    arr, c = arr[:], 0
    for i in range(len(arr)):
        m = i
        for j in range(i + 1, len(arr)):
            c += 1
            if arr[j] < arr[m]:
                m = j
        arr[i], arr[m] = arr[m], arr[i]
    return c


def insertion(arr):
    arr, c = arr[:], 0
    for i in range(1, len(arr)):
        key, j = arr[i], i - 1
        while j >= 0:
            c += 1
            if arr[j] > key:
                arr[j + 1] = arr[j]
                j -= 1
            else:
                break
        arr[j + 1] = key
    return c


def merge_sort(arr):
    comparisons = 0

    def sort(a):
        nonlocal comparisons
        if len(a) <= 1:
            return a
        mid = len(a) // 2
        left, right = sort(a[:mid]), sort(a[mid:])
        out, i, j = [], 0, 0
        while i < len(left) and j < len(right):
            comparisons += 1
            if left[i] <= right[j]:
                out.append(left[i]); i += 1
            else:
                out.append(right[j]); j += 1
        return out + left[i:] + right[j:]

    sort(arr)
    return comparisons


n = 200
cases = {
    "best (sorted)": list(range(n)),
    "average (random)": random.sample(range(n), n),
    "worst (reversed)": list(range(n, 0, -1)),
}
print(f"n = {n}")
print(f"{'case':<20}{'bubble*':<10}{'selection':<11}{'insertion':<11}{'merge'}")
for label, data in cases.items():
    print(f"{label:<20}{bubble(data):<10}{selection(data):<11}{insertion(data):<11}{merge_sort(data)}")
print("*optimized bubble sort (early exit)")
