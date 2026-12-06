# Day 30 - Project: Person -> Student -> Topper
# Marks are a list of subject marks; percentage = average of the subjects.

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


class Student(Person):
    def __init__(self, name, age, roll, marks):
        super().__init__(name, age)          # parent constructor
        self.roll = roll
        self.marks = marks

    def calculate_percentage(self):
        return sum(self.marks) / len(self.marks) if self.marks else 0

    def display(self):
        super().display()
        print("Roll No:", self.roll)
        print("Marks:", self.marks)
        print(f"Percentage: {self.calculate_percentage():.2f}")


class Topper(Student):
    def display(self):                       # overrides Student.display
        print("*** TOPPER ***")
        super().display()


s1 = Student("Amit", 20, 101, [80, 85, 90])
t1 = Topper("Priya", 19, 102, [95, 98, 92])
s2 = Student("Rahul", 21, 103, [70, 65, 78])

for s in (s1, t1, s2):
    s.display()
    print("-" * 24)

print("Topper MRO:", [c.__name__ for c in Topper.mro()])
