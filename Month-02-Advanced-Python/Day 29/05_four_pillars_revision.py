# Day 29 - E. Four pillars of OOP, one short demo each
from abc import ABC, abstractmethod

# 1. Encapsulation: data hidden behind controlled access
class Account:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def get_balance(self):
        return self.__balance


acc = Account(1000)
acc.deposit(500)
print("Encapsulation :", acc.get_balance())


# 2. Inheritance: child reuses parent
class Person:
    def __init__(self, name):
        self.name = name


class Student(Person):
    def __init__(self, name, roll_no):
        super().__init__(name)
        self.roll_no = roll_no


s = Student("Amit", 101)
print("Inheritance   :", s.name, s.roll_no)


# 3. Polymorphism: same interface, different behaviour
class Dog:
    def sound(self):
        return "Woof"


class Cat:
    def sound(self):
        return "Meow"


print("Polymorphism  :", [a.sound() for a in (Dog(), Cat())])


# 4. Abstraction: abstract class hides implementation behind an interface
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


class Rectangle(Shape):
    def __init__(self, l, w):
        self.l, self.w = l, w

    def area(self):
        return self.l * self.w


print("Abstraction   :", Rectangle(10, 5).area())
