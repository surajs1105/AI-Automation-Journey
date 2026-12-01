# Day 25 - Procedural vs Object-Oriented programming

# Procedural: organised around functions
def display_student(name, roll_no):
    print(name)
    print(roll_no)

display_student("Rahul", 101)


# Object-oriented: organised around classes and objects
class Student:
    def display(self):
        print("Student details")

s1 = Student()
s1.display()
