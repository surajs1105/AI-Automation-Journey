# Python 4: Employee class with salary and bonus calculation
class Employee:
    company = "ASCEND Tech"
    bonus_rate = 10                   # class variable: default bonus %

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def calculate_bonus(self):
        return self.salary * Employee.bonus_rate / 100

    def total_pay(self):
        return self.salary + self.calculate_bonus()

    def display(self):
        print(f"{self.name} ({self.company}) | Salary: {self.salary} | "
              f"Bonus: {self.calculate_bonus()} | Total: {self.total_pay()}")

    @classmethod
    def set_bonus_rate(cls, rate):
        cls.bonus_rate = rate


e1 = Employee("Amit", 50000)
e2 = Employee("Sneha", 80000)
e1.display()
e2.display()

Employee.set_bonus_rate(15)                     # affects every employee
print("--- after bonus rate changed to 15% ---")
e1.display()
e2.display()
