def linear_search(items, target):
    for i, value in enumerate(items):
        if value == target:
            return i
    return -1

print("Index:", linear_search([10, 20, 30, 40, 50], 30))
