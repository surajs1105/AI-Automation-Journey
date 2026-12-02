# Day 26 - Types of inheritance (single, multiple, multilevel, hierarchical, hybrid)

# 1. Single: one child, one parent
class A: 
    def a(self): return "A"
class B(A): pass

# 2. Multiple: one child, several parents
class Father:
    def skills(self): return "driving"
class Mother:
    def talents(self): return "painting"
class Child(Father, Mother): pass

# 3. Multilevel: grandparent -> parent -> child
class Grandparent:
    def house(self): return "ancestral house"
class Parent(Grandparent): pass
class Kid(Parent): pass

# 4. Hierarchical: several children, one parent
class Vehicle:
    def move(self): return "moving"
class Car(Vehicle): pass
class Bike(Vehicle): pass

# 5. Hybrid: combination (here: hierarchical + multiple = the "diamond")
class Base:
    def who(self): return "Base"
class Left(Base): pass
class Right(Base): pass
class Bottom(Left, Right): pass

print("Single      :", B().a())
print("Multiple    :", Child().skills(), "+", Child().talents())
print("Multilevel  :", Kid().house())
print("Hierarchical:", Car().move(), "/", Bike().move())
print("Hybrid      :", Bottom().who())
print("Bottom MRO  :", [c.__name__ for c in Bottom.__mro__])   # method resolution order
