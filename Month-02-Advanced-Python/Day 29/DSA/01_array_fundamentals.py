# Day 29 - GATE: Arrays - indexing, traversal, insertion, deletion, linear search
# (Python lists are dynamic arrays; the `array` module gives typed arrays.)
from array import array

arr = [10, 20, 30, 40, 50]

# Indexing: access by index is O(1)
print("arr[0]  =", arr[0])
print("arr[2]  =", arr[2])
print("arr[-1] =", arr[-1])

# Traversal: visit each element, O(n)
print("Traversal:", end=" ")
for x in arr:
    print(x, end=" ")
print()

for i in range(len(arr)):
    print(f"index {i} -> {arr[i]}")

# Insertion
arr.append(60)                  # at the end: O(1) amortized
arr.insert(0, 5)                # at the beginning: O(n) - every element shifts right
arr.insert(3, 25)               # in the middle: O(n)
print("After insertions:", arr)

# Deletion
arr.pop()                       # from the end: O(1)
arr.pop(0)                      # from the beginning: O(n) - every element shifts left
arr.remove(25)                  # by value: O(n)
print("After deletions :", arr)

# Linear search: O(n)
target = 40
for i in range(len(arr)):
    if arr[i] == target:
        print(f"{target} found at index {i}")
        break
else:
    print(f"{target} not found")

# A typed array (all elements the same type, compact storage)
nums = array("i", [1, 2, 3, 4])
nums.append(5)
print("array module:", nums, "| itemsize:", nums.itemsize, "bytes")
