# Day 29 - Why index access is O(1) but insertion/deletion at the beginning is O(n)
# We count element moves (shifts) instead of timing, so the result is exact.

def insert_at(arr, index, value):
    """Manual insertion that returns how many elements had to be shifted."""
    arr.append(None)                          # make room
    shifts = 0
    for i in range(len(arr) - 1, index, -1):  # shift right, starting from the end
        arr[i] = arr[i - 1]
        shifts += 1
    arr[index] = value
    return shifts


def delete_at(arr, index):
    shifts = 0
    for i in range(index, len(arr) - 1):      # shift left
        arr[i] = arr[i + 1]
        shifts += 1
    arr.pop()
    return shifts


print(f"{'n':<8}{'insert@begin':<15}{'insert@end':<13}{'delete@begin':<15}{'access arr[i]'}")
for n in (10, 100, 1000):
    a = list(range(n))
    s_begin = insert_at(a[:], 0, -1)
    s_end = insert_at(a[:], len(a), -1)
    d_begin = delete_at(a[:], 0)
    print(f"{n:<8}{s_begin:<15}{s_end:<13}{d_begin:<15}0 (direct)")

# Address formula: address(arr[i]) = base + i * element_size  -> one multiplication + one add
base, size = 1000, 4
for i in (0, 1, 5, 100):
    print(f"arr[{i}] is at address {base + i * size}")
