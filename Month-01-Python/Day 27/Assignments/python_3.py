# Python 3: Instance, class and static methods
class Student:
    college = "ABC College"

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display(self):                              # instance method (self)
        print(f"{self.name}: {self.marks} marks at {self.college}")

    @classmethod
    def change_college(cls, new_name):              # class method (cls)
        cls.college = new_name

    @classmethod
    def from_string(cls, text):                     # class method as alternative constructor
        name, marks = text.split("-")
        return cls(name, int(marks))

    @staticmethod
    def is_pass(marks):                             # static method (no self / cls)
        return marks >= 40


s = Student("Rahul", 75)
s.display()

Student.change_college("XYZ College")
s.display()

s2 = Student.from_string("Priya-88")
s2.display()

print("75 pass?", Student.is_pass(75))
print("30 pass?", Student.is_pass(30))
