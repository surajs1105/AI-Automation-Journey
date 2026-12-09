# Python 2: Handle ValueError when the user enters text instead of a number
def to_number(text):
    try:
        return float(text)
    except ValueError:
        print(f"'{text}' is not a valid number")
        return None


for sample in ("42", "3.14", "hello", "", "12abc"):
    print(repr(sample), "->", to_number(sample))


# Interactive version: keep asking until the input is valid
def ask_number():
    while True:
        try:
            return float(input("Enter a number: "))
        except ValueError:
            print("Please enter a valid number.")

# print(ask_number())      # uncomment to try it
