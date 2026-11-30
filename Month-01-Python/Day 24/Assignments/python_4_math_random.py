# Python 4: Use math and random modules in a program
import math
import random

radius = random.randint(1, 10)
area = math.pi * radius ** 2
circumference = 2 * math.pi * radius

print("Random radius  :", radius)
print(f"Area           : {area:.2f}")
print(f"Circumference  : {circumference:.2f}")
print("Rounded up     :", math.ceil(area))
print("Rounded down   :", math.floor(area))

marks = [random.randint(40, 100) for _ in range(5)]
print("Random marks   :", marks)
print("Lucky student  :", random.choice(["Amit", "Rahul", "Sneha", "Priya", "Kiran"]))
