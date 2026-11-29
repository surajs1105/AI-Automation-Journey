# Day 23 - try / except / else / finally
#   try     : code that may raise an exception
#   except  : runs when a matching exception occurs
#   else    : runs when NO exception occurs
#   finally : runs ALWAYS (cleanup)
try:
    num = int(input("Enter a number: "))
except ValueError:
    print("Invalid input!")
else:
    print("You entered:", num)
finally:
    print("Program execution finished.")
