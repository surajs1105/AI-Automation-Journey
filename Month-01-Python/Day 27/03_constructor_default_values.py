# Day 27 - Constructor with default parameter values
# (Python has no traditional constructor overloading; default arguments cover it)
class Student:
    def __init__(self, name="Unknown", roll_no=0):
        self.name = name
        self.roll_no = roll_no


s1 = Student()
s2 = Student("Priya", 102)
s3 = Student(roll_no=103)          # keyword argument: only roll_no given

print(s1.name)
print(s2.name)
print(s3.name, s3.roll_no)
