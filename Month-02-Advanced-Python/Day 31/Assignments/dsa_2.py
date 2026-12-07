# DSA 2: Delete an element by index
def delete_by_index(arr, index):
    if index < 0 or index >= len(arr):
        raise IndexError("index out of range")
    removed = arr[index]
    for i in range(index, len(arr) - 1):
        arr[i] = arr[i + 1]              # shift left
    arr.pop()
    return removed


numbers = [10, 20, 30, 40, 50]
print("Before:", numbers)
print("Deleted:", delete_by_index(numbers, 2), "->", numbers)
print("Deleted:", delete_by_index(numbers, 0), "->", numbers)

try:
    delete_by_index(numbers, 10)
except IndexError as e:
    print("Error:", e)

# Built-in equivalents: numbers.pop(i) or del numbers[i]
