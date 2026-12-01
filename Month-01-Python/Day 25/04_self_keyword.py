# Day 25 - Understanding self
class Student:
    def __init__(self, name):
        self.name = name

    def display(self):
        print("Student Name:", self.name)


s1 = Student("Rahul")
s2 = Student("Priya")

s1.display()
s2.display()

# s1.display() is the same as passing the object explicitly:
Student.display(s1)
