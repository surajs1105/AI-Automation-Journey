# Python 5: Student Management System using OOP
# Requirements: name, roll number, marks | percentage method | display method |
# class variable college | static method to validate marks | at least two objects.
#
# Note: the lesson's example shows Marks: 450 with Percentage: 90%, so marks are the TOTAL
# out of 500, while the text says valid marks are 0-100. Both are supported: the static
# method checks a mark against any maximum (default 100); the Student validates its total
# against total_marks (500).

class Student:
    college = "DYPTU"                      # class variable
    total_marks = 500                      # maximum total

    def __init__(self, name, roll_no, marks):
        if not Student.is_valid_marks(marks, Student.total_marks):
            raise ValueError(f"Marks must be between 0 and {Student.total_marks}")
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def calculate_percentage(self):
        return self.marks / Student.total_marks * 100

    def display(self):
        print("Student Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks)
        print(f"Percentage: {self.calculate_percentage():g}%")
        print("College:", Student.college)

    @staticmethod
    def is_valid_marks(marks, maximum=100):
        return 0 <= marks <= maximum


s1 = Student("Amit", 101, 450)
s2 = Student("Rahul", 102, 380)
s1.display()
print()
s2.display()

print("\nStatic method checks:")
print("is_valid_marks(85)       ->", Student.is_valid_marks(85))
print("is_valid_marks(150)      ->", Student.is_valid_marks(150))
print("is_valid_marks(-5)       ->", Student.is_valid_marks(-5))
print("is_valid_marks(450, 500) ->", Student.is_valid_marks(450, 500))

try:
    Student("Priya", 103, 600)
except ValueError as e:
    print("Error:", e)
