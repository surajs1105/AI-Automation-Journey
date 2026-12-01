# Python 2: Add a constructor using __init__()
class Student:
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no


s = Student("Priya", 102)
print("Name   :", s.name)
print("Roll No:", s.roll_no)
