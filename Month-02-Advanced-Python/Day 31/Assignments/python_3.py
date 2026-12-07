# Python 3: Student class using @property for age
class Student:
    def __init__(self, name, age):
        self.name = name
        self.__age = age

    @property
    def age(self):                       # read like an attribute: s.age
        return self.__age


s = Student("Priya", 19)
print(s.name, "is", s.age, "years old")      # no parentheses

try:
    s.age = 25                           # no setter defined yet -> read-only
except AttributeError as e:
    print("AttributeError:", e)
