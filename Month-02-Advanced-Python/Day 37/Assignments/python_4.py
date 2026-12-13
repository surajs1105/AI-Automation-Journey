# Python 4: map() - convert all names to uppercase
names = ["suraj", "rahul", "amit"]

upper_names = list(map(lambda name: name.upper(), names))
print(upper_names)

# Same result with the method itself (no lambda needed)
print(list(map(str.upper, names)))

# Bonus: capitalise instead
print(list(map(str.capitalize, names)))
