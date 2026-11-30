# Method 1 – Import complete module
import math
print(math.sqrt(25))

# Method 2 – Import a specific function
from math import sqrt
print(sqrt(36))

# Method 3 – Import multiple functions
from math import sqrt, factorial
print(sqrt(49))
print(factorial(5))

# Method 4 – Using an alias
import math as m
print(m.pi)
print(m.sqrt(64))