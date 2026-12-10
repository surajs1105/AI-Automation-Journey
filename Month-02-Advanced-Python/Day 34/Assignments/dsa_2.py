# DSA 2: Binary search on a sorted list
def binary_search(numbers, target):
    low, high = 0, len(numbers) - 1
    while low <= high:
        mid = (low + high) // 2
        if numbers[mid] == target:
            return mid
        elif numbers[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


numbers = sorted([70, 10, 50, 30, 60, 20, 40])      # must be sorted first
print("Sorted list:", numbers)
for t in (50, 10, 70, 35):
    index = binary_search(numbers, t)
    print(f"{t}:", f"found at index {index}" if index != -1 else "not found (-1)")
