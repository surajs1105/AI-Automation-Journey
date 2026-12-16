# Day 40 - @classmethod, @staticmethod and a custom decorator all use the same @ syntax
from functools import wraps


def shout(func):                                    # custom decorator: adds behaviour
    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs).upper()
    return wrapper


class Student:
    college = "DYPTU"

    def __init__(self, name):
        self.name = name

    @classmethod                                    # receives the class (cls)
    def get_college(cls):
        return cls.college

    @staticmethod                                   # receives nothing automatically
    def is_valid(marks):
        return 0 <= marks <= 100

    @shout                                          # custom: modifies the function's result
    def describe(self):
        return f"{self.name} studies at {self.college}"


s = Student("Suraj")
print(Student.get_college())
print(Student.is_valid(85))
print(s.describe())
