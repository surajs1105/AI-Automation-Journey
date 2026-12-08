# Day 32 - Static method as a utility that belongs to a class
class Student:
    @staticmethod
    def validate_marks(marks):
        return 0 <= marks <= 100


print(Student.validate_marks(85))
print(Student.validate_marks(120))
