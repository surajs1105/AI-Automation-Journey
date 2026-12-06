# Day 30 - B. Types of inheritance

# 1. Single: one parent -> one child
class Parent:
    def hello(self): return "Hello from Parent"
class Child(Parent): pass

# 2. Multiple: two or more parents -> one child
class Father:
    def skill(self): return "driving"
class Mother:
    def talent(self): return "painting"
class Kid(Father, Mother): pass

# 3. Multilevel: grandparent -> parent -> child
class Grandparent:
    def house(self): return "ancestral house"
class Mid(Grandparent): pass
class Grandchild(Mid): pass

# 4. Hierarchical: one parent -> multiple children
class Vehicle:
    def move(self): return "moving"
class Car(Vehicle): pass
class Bike(Vehicle): pass

# 5. Hybrid: combination (hierarchical + multiple = diamond)
class Base:
    def who(self): return "Base"
class Left(Base): pass
class Right(Base): pass
class Bottom(Left, Right): pass

print("Single      :", Child().hello())
print("Multiple    :", Kid().skill(), "+", Kid().talent())
print("Multilevel  :", Grandchild().house())
print("Hierarchical:", Car().move(), "/", Bike().move())
print("Hybrid      :", Bottom().who())
