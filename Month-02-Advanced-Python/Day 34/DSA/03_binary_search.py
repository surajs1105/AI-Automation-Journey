# Day 34 - Binary search (O(log n)) - requires sorted data
numbers = [10, 20, 30, 40, 50, 60, 70]
target = 50

low = 0
high = len(numbers) - 1

while low <= high:
    mid = (low + high) // 2
    if numbers[mid] == target:
        print("Found at index:", mid)
        break
    elif numbers[mid] < target:
        low = mid + 1
    else:
        high = mid - 1
