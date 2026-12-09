# Day 33 - Handling several exceptions together  (try index: 1, 7, abc)
try:
    numbers = [10, 20, 30]
    index = int(input("Enter index: "))
    print(numbers[index])
except (ValueError, IndexError) as error:
    print("Error:", error)
