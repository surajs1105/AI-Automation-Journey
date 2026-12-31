def linear_search(values, target):
    for index, value in enumerate(values):
        if value == target:
            return index
    return -1


def binary_search(values, target):
    """Binary search requires values to be sorted in ascending order."""
    low, high = 0, len(values) - 1
    while low <= high:
        mid = (low + high) // 2
        if values[mid] == target:
            return mid
        if values[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def selection_sort(values):
    result = values.copy()
    for i in range(len(result)):
        min_index = i
        for j in range(i + 1, len(result)):
            if result[j] < result[min_index]:
                min_index = j
        result[i], result[min_index] = result[min_index], result[i]
    return result


if __name__ == "__main__":
    data = [8, 3, 5, 1]
    print("Linear search for 5:", linear_search(data, 5))
    sorted_data = sorted(data)
    print("Binary search for 5:", binary_search(sorted_data, 5))
    print("Selection sort:", selection_sort(data))
