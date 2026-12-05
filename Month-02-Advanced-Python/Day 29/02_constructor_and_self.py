# Day 29 - B. Constructor (__init__) and self
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display(self):
        print(self.name, self.marks)


s1 = Student("Suraj", 85)
s1.display()
