# Python 4: try-except-else-finally
def convert(text):
    try:
        num = int(text)
    except ValueError:
        print("Invalid input!")
    else:                        # only when no exception occurred
        print("You entered:", num)
    finally:                     # always runs
        print("Program execution finished.\n")


convert("25")
convert("hello")
