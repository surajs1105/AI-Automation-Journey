# Python 2: Methods to increase salary and display salary
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary

    def increase_salary(self, amount=0, percent=0):
        if amount < 0 or percent < 0:
            print("Invalid increase: values cannot be negative")
            return
        self.__salary += amount + self.__salary * percent / 100

    def display_salary(self):
        print(f"{self.name}'s salary: Rs. {self.__salary:,.2f}")


e = Employee("Amit", 40000)
e.display_salary()
e.increase_salary(amount=5000)
e.display_salary()
e.increase_salary(percent=10)
e.display_salary()
e.increase_salary(amount=-100)           # rejected
e.display_salary()
