# Python 1: Student class with default and parameterized initialization
class Student:
    def __init__(self, name="Unknown", roll_no=0):
        self.name = name
        self.roll_no = roll_no

    def display(self):
        print(f"Roll No: {self.roll_no} | Name: {self.name}")


Student().display()                   # default values
Student("Priya", 102).display()       # parameterized
Student(roll_no=103).display()        # mix: name default, roll_no given
