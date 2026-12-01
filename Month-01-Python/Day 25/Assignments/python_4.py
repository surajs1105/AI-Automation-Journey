# Python 4: display_details() and calculate_percentage() methods
class Student:
    def __init__(self, name, roll_no, marks, total=500):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks
        self.total = total

    def display_details(self):
        print("Name      :", self.name)
        print("Roll No   :", self.roll_no)
        print("Marks     :", f"{self.marks}/{self.total}")
        print("Percentage:", f"{self.calculate_percentage():.2f}%")

    def calculate_percentage(self):
        return self.marks / self.total * 100


Student("Rahul", 101, 425).display_details()
print()
Student("Priya", 102, 450).display_details()
print()
Student("Amit", 103, 190, total=250).display_details()     # different total
