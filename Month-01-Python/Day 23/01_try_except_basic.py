# Day 23 - Exceptions and the try-except block

# Without handling, this would crash with ZeroDivisionError:
#   a = 10
#   b = 0
#   print(a / b)

try:
    a = 10
    b = 0
    result = a / b
    print(result)
except:                      # bare except: catches everything (avoid in real code)
    print("Something went wrong!")
