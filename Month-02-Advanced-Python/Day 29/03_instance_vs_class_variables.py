# Day 29 - C. Instance vs class variables
class Student:
    college = "DYPTU"            # class variable (shared)

    def __init__(self, name):
        self.name = name         # instance variable (per object)


s1 = Student("Amit")
s2 = Student("Rahul")

print(s1.name)
print(s2.name)
print(s1.college)

# Changing the class variable affects all objects that have not shadowed it
Student.college = "New College"
print(s1.college, s2.college)
