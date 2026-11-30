# Day 24 - Different ways to import

# Method 1 - import the complete module
import math
print(math.sqrt(25))                 # 5.0

# Method 2 - import a specific function
from math import sqrt
print(sqrt(36))                      # 6.0

# Method 3 - import multiple functions
from math import sqrt, factorial
print(sqrt(49))                      # 7.0
print(factorial(5))                  # 120

# Method 4 - alias
import math as m
print(m.pi)
print(m.sqrt(64))
