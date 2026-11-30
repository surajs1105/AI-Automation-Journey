# Day 24 - Important built-in modules: math, random, datetime, os, json
import math
import random
import os
import json
from datetime import datetime

# math
number = 25
print("Square root:", math.sqrt(number))
print("Factorial:", math.factorial(5))
print("Ceiling:", math.ceil(4.3))
print("Floor:", math.floor(4.8))

# random (output varies)
print("Random number:", random.randint(1, 100))
print("Random choice:", random.choice(["Amit", "Rahul", "Sneha"]))
print("Random float :", random.random())

# datetime
current_time = datetime.now()
print(current_time)

# os
print("Current directory:", os.getcwd())
print("Files here:", sorted(os.listdir("."))[:5], "...")

# json
student = {"roll_no": 101, "name": "Amit", "marks": 85}
text = json.dumps(student)                  # dict -> JSON string
print("dumps:", text)
print("loads:", json.loads(text))           # JSON string -> dict
