# DSA 3: Why does Binary Search require sorted data?
#
# Binary search compares the target with the MIDDLE element and then throws away
# one half of the array:
#   target > middle  -> keep only the right half
#   target < middle  -> keep only the left half
# That decision is only correct if the array is sorted: then everything left of the
# middle is <= middle and everything right of it is >= middle.
# In an unsorted array the comparison tells us nothing about where the target is, so
# discarding half could throw the target away.  Sorted order is what makes O(log n) possible.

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


sorted_arr = [10, 20, 30, 40, 50, 60, 70]
unsorted_arr = [40, 10, 70, 20, 60, 30, 50]

target = 60            # present in both arrays
print("Sorted  :", sorted_arr, "-> search 60 ->", binary_search(sorted_arr, target))
print("Unsorted:", unsorted_arr, "-> search 60 ->", binary_search(unsorted_arr, target),
      "(WRONG: 60 is at index 4, but -1 means 'not found')")

# Fix: sort first (O(n log n)), then search (O(log n)), or use linear search (O(n)).
print("After sorting:", binary_search(sorted(unsorted_arr), target))
