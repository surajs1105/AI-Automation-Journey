# Day 39 - **kwargs collects any number of keyword arguments into a DICTIONARY
def student_details(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)


student_details(
    name="Suraj",
    age=24,
    branch="Computer Engineering",
    marks=85
)


def show(**kwargs):
    print(kwargs, type(kwargs).__name__)


show(a=1, b=2)                          # {'a': 1, 'b': 2} dict
