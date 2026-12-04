# Student class (OOP) - integrated from Day 27

class Student:
    college = "Ashokrao Mane Polytechnic"          # class variable

    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.__marks = list(marks)                 # encapsulated

    def calculate_percentage(self):
        if not self.__marks:
            return 0
        return sum(self.__marks) / len(self.__marks)

    def get_marks(self):
        return self.__marks.copy()

    def display_details(self):
        print("\nStudent Details")
        print("Name:", self.name)
        print("Roll No:", self.roll_no)
        print("College:", self.college)
        print("Marks:", self.__marks)
        print(f"Percentage: {self.calculate_percentage():.2f}")
        print("Result:", "PASS" if self.is_pass(self.calculate_percentage()) else "FAIL")

    @classmethod
    def change_college(cls, name):
        cls.college = name

    @staticmethod
    def is_pass(percentage):
        return percentage >= 40
