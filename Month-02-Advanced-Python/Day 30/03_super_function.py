# Day 30 - C. super(): call the parent's constructor
class Person:
    def __init__(self, name):
        self.name = name


class Student(Person):
    def __init__(self, name, roll):
        super().__init__(name)         # parent sets self.name
        self.roll = roll


s = Student("Amit", 101)
print(s.name)
print(s.roll)
