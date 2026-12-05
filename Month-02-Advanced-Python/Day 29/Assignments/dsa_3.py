# DSA 3: Sum and average of the elements (O(n))
numbers = [45, 12, 78, 23, 56, 89, 34, 67, 90, 21]

total = 0
for x in numbers:
    total += x

average = total / len(numbers)
print("Sum    :", total)
print("Average:", average)
print("Check with sum():", sum(numbers))
