# Day 25 - Project: Student class (start of the OOP conversion)
# Save as student.py when you integrate it into StudentMarksManagement/.

class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def calculate_percentage(self):
        return self.marks / 5          # marks out of 500

    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks)
        print("Percentage:", self.calculate_percentage())


if __name__ == "__main__":
    student1 = Student("Rahul", 101, 425)
    student2 = Student("Priya", 102, 450)
    student3 = Student("Amit", 103, 380)     # third object (project task)

    for student in (student1, student2, student3):
        student.display()
        print("-" * 20)
