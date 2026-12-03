# Day 27 - Instance, class and static methods
class Student:
    college = "ABC College"

    def __init__(self, name):
        self.name = name

    # Instance method: works with object data via self
    def display(self):
        print(self.name, "-", self.college)

    # Class method: works with class data via cls
    @classmethod
    def change_college(cls, new_name):
        cls.college = new_name

    # Static method: utility, receives neither self nor cls
    @staticmethod
    def is_pass(marks):
        return marks >= 40


s1 = Student("Rahul")
s1.display()

Student.change_college("XYZ College")
print(Student.college)
s1.display()

print(Student.is_pass(75))
print(Student.is_pass(30))
print(s1.is_pass(40))                # also callable through an object
