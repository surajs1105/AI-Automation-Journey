def linear_search(a, target):
    for i, x in enumerate(a):
        if x == target:
            return i
    return -1

print(linear_search([10, 20, 30, 40, 50], 30))
