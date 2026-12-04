# Day 28 - OOP: four pillars + class/instance/static methods
from abc import ABC, abstractmethod


# Abstraction: abstract base class
class Person(ABC):
    @abstractmethod
    def role(self):
        pass


# Encapsulation: private-style __marks
class Student(Person):
    college = "Ashokrao Mane Polytechnic"           # class variable

    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.__marks = marks

    def role(self):
        return "Student"

    def calculate_percentage(self):
        return sum(self.__marks) / len(self.__marks) if self.__marks else 0

    def get_marks(self):
        return self.__marks.copy()

    def display(self):
        print(f"{self.role()}: {self.name} ({self.roll_no}) - {self.calculate_percentage():.2f}%")

    @classmethod                                    # works with class data (cls)
    def change_college(cls, name):
        cls.college = name

    @staticmethod                                   # utility, no self / cls
    def is_pass(percentage):
        return percentage >= 40


# Inheritance + Polymorphism (method overriding)
class Topper(Student):
    def role(self):
        return "TOPPER"

    def display(self):
        print("*** TOPPER ***")
        super().display()


students = [Student("Rahul", 101, [80, 85, 90]),
            Topper("Priya", 102, [95, 98, 92]),
            Student("Amit", 103, [35, 40, 30])]

for s in students:
    s.display()                                      # same call, different behaviour

print("Rahul passed:", Student.is_pass(students[0].calculate_percentage()))
Student.change_college("New Polytechnic")
print(students[0].college, "|", students[2].college)

try:
    Person()                                         # abstract: cannot instantiate
except TypeError as e:
    print("TypeError:", e)
