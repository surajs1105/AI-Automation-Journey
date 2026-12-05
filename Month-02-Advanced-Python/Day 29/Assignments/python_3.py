# Python 3: Instance and class variables
class Student:
    college = "DYPTU"                 # class variable

    def __init__(self, name):
        self.name = name              # instance variable


s1 = Student("Amit")
s2 = Student("Rahul")

print("Instance variables:", s1.name, "|", s2.name)
print("Class variable    :", s1.college, "|", s2.college)

Student.college = "New College"       # changes it for all objects
print("After class change:", s1.college, "|", s2.college)

s1.college = "Private College"        # creates an instance attribute only on s1
print("After s1 change   :", s1.college, "|", s2.college, "| class:", Student.college)
