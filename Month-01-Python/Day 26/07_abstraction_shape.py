# Day 26 - Abstraction using the abc module
from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


r1 = Rectangle(10, 5)
print(r1.area())                       # 50

try:
    s = Shape()                        # cannot instantiate an abstract class
except TypeError as e:
    print("TypeError:", e)
