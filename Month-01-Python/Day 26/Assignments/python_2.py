# Python 2: Employee and Teacher classes using inheritance
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print("Name  :", self.name)
        print("Salary:", self.salary)


class Teacher(Employee):
    def __init__(self, name, salary, subject):
        super().__init__(name, salary)
        self.subject = subject

    def teach(self):
        print(f"{self.name} is teaching {self.subject}")


t = Teacher("Rahul", 30000, "Python")
t.display()
t.teach()
print("Is Teacher an Employee?", isinstance(t, Employee))
