# DSA 2: Selection Sort (O(n^2) in all cases)
def selection_sort(arr):
    arr = arr[:]
    n = len(arr)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr


data = [64, 25, 12, 22, 11]
print("Before:", data)
print("After :", selection_sort(data))
