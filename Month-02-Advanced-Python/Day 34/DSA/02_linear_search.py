# Day 34 - Linear search (best O(1), worst O(n))
numbers = [10, 20, 30, 40, 50]
target = 40

for i in range(len(numbers)):
    if numbers[i] == target:
        print("Found at index:", i)
        break
