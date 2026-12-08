# Day 32 - Class method: works with the class itself (cls)
class Student:
    college = "DYP University"

    @classmethod
    def change_college(cls, new_name):
        cls.college = new_name


print(Student.college)
Student.change_college("Shivaji University")      # no object needed
print(Student.college)
