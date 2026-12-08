# DSA 2: Binary Search (best O(1), worst O(log n)) - needs sorted data
def binary_search(arr, target):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


numbers = [10, 20, 30, 40, 50, 60, 70, 80]
for t in (40, 10, 80, 35):
    idx = binary_search(numbers, t)
    print(f"{t}:", f"found at index {idx}" if idx != -1 else "not found")
