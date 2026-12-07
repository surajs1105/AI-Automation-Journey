# Day 31 - @property with a validating setter
class Student:
    def __init__(self, marks):
        self.marks = marks               # goes through the setter, so it is validated too

    @property
    def marks(self):                     # getter: s1.marks
        return self.__marks

    @marks.setter
    def marks(self, value):              # setter: s1.marks = 95
        if 0 <= value <= 100:
            self.__marks = value
        else:
            raise ValueError("Marks must be 0 to 100")


s1 = Student(85)
print(s1.marks)
s1.marks = 95
print(s1.marks)

for bad in (150, -5):
    try:
        s1.marks = bad
    except ValueError as e:
        print(f"Rejected {bad}:", e)
print("Marks still:", s1.marks)

try:
    Student(200)                         # invalid value is rejected at creation as well
except ValueError as e:
    print("Student(200):", e)
