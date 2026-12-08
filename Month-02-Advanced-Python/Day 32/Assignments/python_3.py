# Python 3: Student class with a static method to validate marks
class Student:
    def __init__(self, name, marks):
        if not Student.validate_marks(marks):
            raise ValueError("Marks must be between 0 and 100")
        self.name = name
        self.marks = marks

    @staticmethod
    def validate_marks(marks):
        return 0 <= marks <= 100


for m in (85, 100, 0, 120, -5):
    print(f"validate_marks({m}) ->", Student.validate_marks(m))

s = Student("Amit", 85)
print("Created:", s.name, s.marks)

try:
    Student("Priya", 150)
except ValueError as e:
    print("Error:", e)
