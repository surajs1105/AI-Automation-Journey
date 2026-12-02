# Python 3: Multilevel inheritance with three classes
class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print("Hi, I am", self.name)


class Student(Person):
    def __init__(self, name, roll_no):
        super().__init__(name)
        self.roll_no = roll_no

    def show_roll(self):
        print("Roll number:", self.roll_no)


class GraduateStudent(Student):
    def __init__(self, name, roll_no, thesis):
        super().__init__(name, roll_no)
        self.thesis = thesis

    def show_thesis(self):
        print("Thesis topic:", self.thesis)


g = GraduateStudent("Priya", 102, "AI Automation")
g.introduce()          # from Person (grandparent)
g.show_roll()          # from Student (parent)
g.show_thesis()        # from GraduateStudent (itself)
print("MRO:", [c.__name__ for c in GraduateStudent.__mro__])
