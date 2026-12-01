# Day 25 - Instance variables and instance methods
class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display_details(self):
        print("Name:", self.name)
        print("Roll No:", self.roll_no)
        print("Marks:", self.marks)

    def calculate_percentage(self):
        return self.marks / 5          # assumption: marks are out of 500


s1 = Student("Rahul", 101, 425)
s1.display_details()
print("Percentage:", s1.calculate_percentage())
