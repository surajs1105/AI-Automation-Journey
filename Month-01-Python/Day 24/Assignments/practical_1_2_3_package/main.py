# Practical 3: import functions from the package modules into main.py
# Run from this folder:  python main.py
from mypackage.greetings import greet
from mypackage import maths_utils

print(greet("Suraj"))
print("square(7)     =", maths_utils.square(7))
print("average       =", maths_utils.average([85, 90, 78]))
