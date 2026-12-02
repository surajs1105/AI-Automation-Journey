# Day 26 - Inheritance: Employee (parent) -> Teacher (child)
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)


class Teacher(Employee):
    def teach(self):
        print(self.name, "is teaching")


t1 = Teacher("Rahul", 30000)
t1.display()          # inherited from Employee
t1.teach()
