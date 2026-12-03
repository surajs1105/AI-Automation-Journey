# Day 27 - Default constructor (no custom arguments)
class Student:
    def __init__(self):
        self.name = "Unknown"
        self.roll_no = 0


s1 = Student()
print(s1.name)
print(s1.roll_no)
