# Python 1: Employee class with a private salary attribute
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary           # private-style

    def get_salary(self):
        return self.__salary


e = Employee("Amit", 40000)
print(e.name, "earns", e.get_salary())

try:
    print(e.__salary)                    # cannot be accessed directly
except AttributeError as err:
    print("AttributeError:", err)
