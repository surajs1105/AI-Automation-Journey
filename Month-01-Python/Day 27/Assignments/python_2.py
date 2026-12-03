# Python 2: Class variables and instance variables
class Student:
    college = "ABC College"           # class variable
    count = 0                         # class variable used as a counter

    def __init__(self, name, roll_no):
        self.name = name              # instance variables
        self.roll_no = roll_no
        Student.count += 1


s1 = Student("Rahul", 101)
s2 = Student("Priya", 102)

print("Students created:", Student.count)
print(s1.name, s1.college)
print(s2.name, s2.college)

Student.college = "XYZ College"                   # changes for all objects
print("After class change:", s1.college, s2.college)

s1.college = "Private College"                    # instance attribute for s1 only
print("After instance change:", s1.college, s2.college, "| class:", Student.college)
