# DSA 1: Insert an element at the beginning of a list
numbers = [20, 30, 40, 50]
print("Before:", numbers)

# Using the built-in (O(n): every element shifts right)
numbers.insert(0, 10)
print("After insert(0, 10):", numbers)

# Manual version showing the shifting
def insert_beginning(arr, value):
    arr.append(None)                     # make room
    for i in range(len(arr) - 1, 0, -1):
        arr[i] = arr[i - 1]              # shift right
    arr[0] = value


arr = [20, 30, 40, 50]
insert_beginning(arr, 10)
print("Manual version     :", arr)
