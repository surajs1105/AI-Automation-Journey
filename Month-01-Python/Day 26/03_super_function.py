# Day 26 - super(): call the parent class's methods
class Person:
    def __init__(self, name):
        self.name = name


class Student(Person):
    def __init__(self, name, roll_no):
        super().__init__(name)        # let Person set self.name
        self.roll_no = roll_no


s1 = Student("Rahul", 101)
print(s1.name)
print(s1.roll_no)
