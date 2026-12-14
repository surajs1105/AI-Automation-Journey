# Python 4: Set comprehension - unique fruit names
fruits = ["apple", "banana", "apple", "mango", "banana"]
unique = {fruit for fruit in fruits}

print(unique)                 # order may vary
print(sorted(unique))
print("Removed", len(fruits) - len(unique), "duplicates")
