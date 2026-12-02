# Day 26 - Project: Student class with encapsulation + inheritance + polymorphism
# Save as student.py when integrating into StudentMarksManagement/.
# Note: marks is now a LIST of subject marks (changed from the single total used on Day 25).

class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.__marks = marks                 # encapsulated

    def calculate_percentage(self):
        if not self.__marks:
            return 0
        return sum(self.__marks) / len(self.__marks)    # average of subjects (each out of 100)

    def get_marks(self):
        return self.__marks.copy()           # copy so callers can't change the original

    def display(self):
        print("Name:", self.name)
        print("Roll No:", self.roll_no)
        print("Marks:", self.__marks)
        print("Percentage:", self.calculate_percentage())


class Topper(Student):
    def display(self):                       # overriding -> polymorphism
        print("TOPPER STUDENT")
        super().display()


if __name__ == "__main__":
    s1 = Student("Rahul", 101, [85, 90, 80])
    s2 = Topper("Priya", 102, [95, 98, 92])
    s3 = Student("Amit", 103, [70, 65, 78])      # third object (project task)

    for s in (s1, s2, s3):
        s.display()
        print("-" * 24)

    # Encapsulation check
    marks = s1.get_marks()
    marks.append(0)                              # changes only the copy
    print("Original marks unchanged:", s1.get_marks())
