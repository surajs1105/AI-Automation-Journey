# Python 2: Create three Student objects
class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print(self.roll_no, self.name, self.marks)


s1 = Student("Amit", 101, 450)
s2 = Student("Rahul", 102, 420)
s3 = Student("Priya", 103, 475)

for s in (s1, s2, s3):
    s.display()
