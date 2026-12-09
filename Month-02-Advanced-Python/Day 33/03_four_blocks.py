# Day 33 - try / except / else / finally  (try input: 0, 5, hello)
try:
    number = int(input("Enter a number: "))
    result = 100 / number
except ValueError:
    print("Please enter a valid number")
except ZeroDivisionError:
    print("Number cannot be zero")
else:
    print("Result:", result)               # only when no exception occurred
finally:
    print("Program execution finished")    # always runs
