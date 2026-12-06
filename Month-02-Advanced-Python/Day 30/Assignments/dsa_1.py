# DSA 1: Array insertion at a given position (O(n))
def insert_at(arr, position, value):
    if position < 0 or position > len(arr):
        raise IndexError("position out of range")
    arr.append(None)
    for i in range(len(arr) - 1, position, -1):
        arr[i] = arr[i - 1]          # shift elements right
    arr[position] = value


arr = [10, 20, 30, 40, 50]
print("Before:", arr)
insert_at(arr, 2, 25)
print("Insert 25 at index 2:", arr)
insert_at(arr, 0, 5)
print("Insert 5 at index 0 :", arr)
insert_at(arr, len(arr), 99)
print("Insert 99 at end    :", arr)

try:
    insert_at(arr, 50, 1)
except IndexError as e:
    print("Error:", e)
