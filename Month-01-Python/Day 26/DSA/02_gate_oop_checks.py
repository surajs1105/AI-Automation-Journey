# Day 26 - GATE OOP facts, each demonstrated in code
from abc import ABC, abstractmethod


# 1. Encapsulation is not abstraction: encapsulation hides/controls DATA,
#    abstraction hides IMPLEMENTATION behind an interface.

# 2. Overriding -> runtime polymorphism: the method is chosen by the object's real class
class P:
    def show(self): return "P"
class C(P):
    def show(self): return "C"

objs = [P(), C()]
print("Runtime dispatch:", [o.show() for o in objs])

p_ref = C()                       # even if we think of it as a P, C.show runs
print("Dispatch by actual object:", p_ref.show())

# 3. Python supports multiple inheritance
class X: pass
class Y: pass
class Z(X, Y): pass
print("Z bases:", [b.__name__ for b in Z.__bases__])

# 4. Abstract class cannot be instantiated while abstract methods remain
class Shape(ABC):
    @abstractmethod
    def area(self): ...

try:
    Shape()
except TypeError as e:
    print("Shape():", e)

class Incomplete(Shape): pass     # forgot to implement area()
try:
    Incomplete()
except TypeError as e:
    print("Incomplete():", e)

class Square(Shape):
    def __init__(self, s): self.s = s
    def area(self): return self.s ** 2
print("Square(4).area() =", Square(4).area())

# 5. issubclass / isinstance
print("issubclass(C, P):", issubclass(C, P), "| isinstance(C(), P):", isinstance(C(), P))
