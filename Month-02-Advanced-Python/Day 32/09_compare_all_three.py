# Day 32 - Class method vs static method vs decorator, side by side
class Student:
    college = "DYP University"                  # class data

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def describe(self):                         # instance method: self
        return f"{self.name} ({self.marks}) at {self.college}"

    @classmethod
    def from_string(cls, data):                 # class method: cls (class-level work)
        name, marks = data.split(",")
        return cls(name, int(marks))

    @staticmethod
    def is_valid(marks):                        # static method: independent utility
        return 0 <= marks <= 100


def shout(func):                                # decorator: extends behaviour
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs).upper()
    return wrapper


Student.describe = shout(Student.describe)      # decorating by hand

s = Student.from_string("Rahul,85")
print(s.describe())
print(Student.is_valid(85), Student.is_valid(120))
