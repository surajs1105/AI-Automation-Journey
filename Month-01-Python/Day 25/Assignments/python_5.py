# Python 5: Employee class with salary and bonus calculation
class Employee:
    def __init__(self, name, salary, bonus_percent=10):
        self.name = name
        self.salary = salary
        self.bonus_percent = bonus_percent

    def calculate_bonus(self):
        return self.salary * self.bonus_percent / 100

    def total_pay(self):
        return self.salary + self.calculate_bonus()

    def display(self):
        print("Employee   :", self.name)
        print("Salary     :", self.salary)
        print("Bonus      :", self.calculate_bonus(), f"({self.bonus_percent}%)")
        print("Total pay  :", self.total_pay())


Employee("Amit", 50000).display()
print()
Employee("Sneha", 80000, bonus_percent=15).display()
