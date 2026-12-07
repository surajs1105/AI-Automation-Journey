# DSA 3: Linear search without using list.index()
def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1


numbers = [64, 25, 12, 22, 11, 90]
for t in (22, 64, 90, 100):
    idx = linear_search(numbers, t)
    print(f"{t}:", f"found at index {idx}" if idx != -1 else "not found")
