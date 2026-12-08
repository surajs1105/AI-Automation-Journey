# Day 32 - Class method as an alternative constructor
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    @classmethod
    def from_string(cls, data):
        name, marks = data.split(",")
        return cls(name, int(marks))          # cls(...) creates a Student


s1 = Student.from_string("Rahul,85")
print(s1.name)
print(s1.marks)
print(type(s1).__name__)
