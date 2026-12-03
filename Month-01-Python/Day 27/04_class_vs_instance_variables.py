# Day 27 - Class variables vs instance variables
class Student:
    college = "ABC College"              # class variable (shared)

    def __init__(self, name, roll_no):
        self.name = name                 # instance variables (per object)
        self.roll_no = roll_no


s1 = Student("Rahul", 101)
s2 = Student("Priya", 102)

print(s1.college)
print(s2.college)
print(s1.name)
print(s2.name)

# Changing it on the CLASS changes it for everyone
Student.college = "XYZ College"
print("After Student.college = ...:", s1.college, "|", s2.college)

# Assigning on an INSTANCE creates an instance attribute only for that object
s1.college = "PQR College"
print("After s1.college = ...     :", s1.college, "|", s2.college)
print("Class variable unchanged   :", Student.college)
print("s1.__dict__:", s1.__dict__)    # college now appears here
