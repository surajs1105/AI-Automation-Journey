# DSA 2: Find the maximum and minimum elements (single pass, O(n))
numbers = [45, 12, 78, 23, 56, 89, 34, 67, 90, 21]

maximum = minimum = numbers[0]
for x in numbers[1:]:
    if x > maximum:
        maximum = x
    if x < minimum:
        minimum = x

print("Maximum:", maximum)
print("Minimum:", minimum)
print("Check with max()/min():", max(numbers), min(numbers))
