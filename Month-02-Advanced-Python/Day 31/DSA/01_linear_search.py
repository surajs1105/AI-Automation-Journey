# Day 31 - GATE: Linear search, O(n)
arr = [10, 20, 30, 40, 50]

target = 40
for i in range(len(arr)):
    if arr[i] == target:
        print("Found at index:", i)
        break
else:
    print("Not found")

# Best / worst / average comparisons
def comparisons(arr, target):
    count = 0
    for x in arr:
        count += 1
        if x == target:
            break
    return count

print("Best    (first element) :", comparisons(arr, 10))
print("Worst   (last element)  :", comparisons(arr, 50))
print("Worst   (absent)        :", comparisons(arr, 99))
print("Average (present)       :", sum(comparisons(arr, t) for t in arr) / len(arr))
