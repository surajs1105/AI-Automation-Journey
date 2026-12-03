# Python 5: Student class with marks, percentage and pass/fail methods
class Student:
    PASS_PERCENTAGE = 40

    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.__marks = list(marks)

    def total(self):
        return sum(self.__marks)

    def calculate_percentage(self):
        return self.total() / len(self.__marks) if self.__marks else 0

    def has_passed(self):
        # Fail if the average is below 40 or any single subject is below 40
        return (self.calculate_percentage() >= self.PASS_PERCENTAGE
                and all(m >= self.PASS_PERCENTAGE for m in self.__marks))

    def result(self):
        return "PASS" if self.has_passed() else "FAIL"

    def display(self):
        print(f"{self.roll_no} {self.name:<8} marks={self.__marks} "
              f"total={self.total()} pct={self.calculate_percentage():.2f}% -> {self.result()}")


students = [
    Student("Rahul", 101, [80, 85, 90]),
    Student("Priya", 102, [90, 95, 92]),
    Student("Amit", 103, [35, 40, 30]),
    Student("Sneha", 104, [95, 20, 90]),        # high average but failed a subject
]
for s in students:
    s.display()
