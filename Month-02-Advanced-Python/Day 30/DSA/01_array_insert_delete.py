# Day 30 - GATE: array insertion and deletion at a given position
# Both need shifting elements: O(n) in the worst case (position 0).

def insert_at(arr, position, value):
    if position < 0 or position > len(arr):
        raise IndexError("position out of range")
    arr.append(None)                           # make room at the end
    for i in range(len(arr) - 1, position, -1):
        arr[i] = arr[i - 1]                    # shift right
    arr[position] = value


def delete_at(arr, position):
    if position < 0 or position >= len(arr):
        raise IndexError("position out of range")
    removed = arr[position]
    for i in range(position, len(arr) - 1):
        arr[i] = arr[i + 1]                    # shift left
    arr.pop()
    return removed


arr = [10, 20, 30, 40, 50]
print("Original      :", arr)

insert_at(arr, 2, 25)
print("Insert 25 @2  :", arr)

insert_at(arr, 0, 5)
print("Insert 5 @0   :", arr)

print("Deleted       :", delete_at(arr, 1), "->", arr)
print("Deleted       :", delete_at(arr, len(arr) - 1), "->", arr)
