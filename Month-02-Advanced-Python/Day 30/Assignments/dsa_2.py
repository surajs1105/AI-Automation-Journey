# DSA 2: Array deletion at a given position (O(n))
def delete_at(arr, position):
    if position < 0 or position >= len(arr):
        raise IndexError("position out of range")
    removed = arr[position]
    for i in range(position, len(arr) - 1):
        arr[i] = arr[i + 1]          # shift elements left
    arr.pop()
    return removed


arr = [5, 10, 15, 20, 25, 30]
print("Before:", arr)
print("Deleted", delete_at(arr, 1), "->", arr)
print("Deleted", delete_at(arr, 0), "->", arr)
print("Deleted", delete_at(arr, len(arr) - 1), "->", arr)

try:
    delete_at(arr, 10)
except IndexError as e:
    print("Error:", e)
