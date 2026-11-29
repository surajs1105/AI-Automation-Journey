# Python 2: Handle invalid integer input using ValueError
def read_integer(text):
    try:
        return int(text)
    except ValueError:
        print(f"'{text}' is not a valid integer.")
        return None


for sample in ("42", "hello", "3.14", ""):
    print("Result:", read_integer(sample))

# Interactive version:
# while True:
#     try:
#         n = int(input("Enter an integer: "))
#         break
#     except ValueError:
#         print("Invalid input, try again.")
