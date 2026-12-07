# Python 4: Add a setter that rejects negative ages
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age                   # uses the setter, so creation is validated too

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, value):
        if not isinstance(value, int):
            raise TypeError("Age must be an integer")
        if value < 0:
            raise ValueError("Age cannot be negative")
        self.__age = value


s = Student("Priya", 19)
print("Age:", s.age)

s.age = 20
print("Updated age:", s.age)

for bad in (-5, 12.5):
    try:
        s.age = bad
    except (ValueError, TypeError) as e:
        print(f"Rejected {bad!r}:", e)

print("Age is still:", s.age)

try:
    Student("Amit", -1)
except ValueError as e:
    print("Student('Amit', -1):", e)
