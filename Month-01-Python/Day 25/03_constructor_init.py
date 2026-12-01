# Day 25 - Constructor: __init__()
class Student:
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no


s1 = Student("Rahul", 101)
s2 = Student("Priya", 102)

print(s1.name)
print(s2.name)
print(s1.roll_no, s2.roll_no)
