# Day 34 - A for loop uses the iterator protocol behind the scenes
for number in [10, 20, 30]:
    print(number)

print("--- the same thing written manually ---")
numbers = iter([10, 20, 30])
while True:
    try:
        number = next(numbers)
        print(number)
    except StopIteration:
        break
