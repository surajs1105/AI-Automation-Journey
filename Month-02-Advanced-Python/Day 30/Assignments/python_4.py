# Python 4: Method overriding using super()
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)


class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)       # reuse the parent's constructor
        self.team_size = team_size

    def display(self):                       # overrides Employee.display
        super().display()                    # reuse parent's output first
        print("Team size:", self.team_size)  # then extend it


Employee("Amit", 40000).display()
print()
Manager("Sneha", 80000, 6).display()
