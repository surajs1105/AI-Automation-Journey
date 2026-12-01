# Python 3: Three objects with different student details
class Student:
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no


s1 = Student("Rahul", 101)
s2 = Student("Priya", 102)
s3 = Student("Amit", 103)

for s in (s1, s2, s3):
    print(s.roll_no, s.name)
