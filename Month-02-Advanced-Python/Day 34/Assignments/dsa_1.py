# DSA 1: Linear search returning the index of the target
def linear_search(numbers, target):
    for i in range(len(numbers)):
        if numbers[i] == target:
            return i
    return -1


numbers = [10, 20, 30, 40, 50]
for t in (40, 10, 50, 99):
    index = linear_search(numbers, t)
    print(f"{t}:", f"found at index {index}" if index != -1 else "not found (-1)")
