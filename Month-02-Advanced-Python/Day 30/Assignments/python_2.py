# Python 2: Single and multilevel inheritance

# ---- Single inheritance: Vehicle -> Car ----
class Vehicle:
    def start(self):
        print("Vehicle started")


class Car(Vehicle):
    def drive(self):
        print("Car is driving")


print("== Single inheritance ==")
c = Car()
c.start()
c.drive()


# ---- Multilevel inheritance: Person -> Student -> GraduateStudent ----
class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print("Hi, I am", self.name)


class Student(Person):
    def __init__(self, name, roll):
        super().__init__(name)
        self.roll = roll

    def show_roll(self):
        print("Roll number:", self.roll)


class GraduateStudent(Student):
    def __init__(self, name, roll, thesis):
        super().__init__(name, roll)
        self.thesis = thesis

    def show_thesis(self):
        print("Thesis:", self.thesis)


print("\n== Multilevel inheritance ==")
g = GraduateStudent("Priya", 102, "AI Automation")
g.introduce()
g.show_roll()
g.show_thesis()
print("MRO:", [c.__name__ for c in GraduateStudent.mro()])
