# Day 27 - Project: clean OOP Student class
# Save as student.py when integrating into StudentMarksManagement/student_management/.

class Student:
    college = "Ashokrao Mane Polytechnic"          # class variable

    def __init__(self, name, roll_no, marks):
        self.name = name                           # instance variables
        self.roll_no = roll_no
        self.__marks = marks                       # private-style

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
        print("Percentage:", self.calculate_percentage())

    @classmethod
    def change_college(cls, name):
        cls.college = name

    @staticmethod
    def is_pass(percentage):
        return percentage >= 40


if __name__ == "__main__":
    s1 = Student("Rahul", 101, [80, 85, 90])
    s2 = Student("Priya", 102, [90, 95, 92])
    s3 = Student("Amit", 103, [35, 40, 30])          # third object (project task)

    s1.display_details()
    s2.display_details()
    s3.display_details()

    print("\nRahul passed:", Student.is_pass(s1.calculate_percentage()))
    print("Amit passed :", Student.is_pass(s3.calculate_percentage()))

    Student.change_college("New Polytechnic")
    print("After change_college:", s1.college, "|", s2.college, "|", s3.college)
