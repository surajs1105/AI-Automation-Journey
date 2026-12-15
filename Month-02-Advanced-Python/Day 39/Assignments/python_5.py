# Python 5: unpacking a dictionary with ** and displaying its key-value pairs
def show_student(name, age, branch="Not given"):
    print(f"Name: {name} | Age: {age} | Branch: {branch}")


def display_pairs(**kwargs):
    for key, value in kwargs.items():
        print(f"{key} = {value}")


details = {"name": "Suraj", "age": 24, "branch": "Computer"}

show_student(**details)             # keys match the parameter names
print()
display_pairs(**details)            # each pair arrives as a keyword argument
print()

defaults = {"branch": "IT"}
extra = {"name": "Amit", "age": 21}
show_student(**{**defaults, **extra})        # merge two dicts, then unpack
