# Python 3: try, except, else and finally together
def process(text):
    try:
        number = int(text)
        result = 100 / number
    except ValueError:
        print("Please enter a valid number")
    except ZeroDivisionError:
        print("Number cannot be zero")
    else:
        print("Result:", result)
    finally:
        print("Program execution finished\n")


for sample in ("5", "0", "abc"):
    print(f"--- input: {sample}")
    process(sample)
