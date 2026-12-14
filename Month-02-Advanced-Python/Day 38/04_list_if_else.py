# Day 38 - if-else BEFORE the for chooses the value for every item
numbers = [1, 2, 3, 4, 5]
result = ["Even" if x % 2 == 0 else "Odd" for x in numbers]
print(result)

# Compare the two positions of "if":
print("filter (if at the end)   :", [x for x in numbers if x % 2 == 0])           # fewer items
print("choose (if-else in front):", [x if x % 2 == 0 else 0 for x in numbers])    # same length

# Result labels for marks
marks = [25, 45, 67, 30]
print(["Pass" if m >= 40 else "Fail" for m in marks])
