# DSA 4: Linear Search (best O(1), worst O(n))
def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1


numbers = [45, 12, 78, 23, 56, 89, 34, 67, 90, 21]
for target in (56, 45, 21, 100):
    index = linear_search(numbers, target)
    if index != -1:
        print(f"{target} found at index {index}")
    else:
        print(f"{target} not found")
