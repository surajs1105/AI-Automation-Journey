# Day 25 - Class (blueprint) and object (instance)
class Student:
    name = "Rahul"        # class attributes
    roll_no = 101


s1 = Student()
print(s1.name)
print(s1.roll_no)

# Many objects from the same class - each is a separate object
class Empty:
    pass


a = Empty()
b = Empty()
c = Empty()
print(a is b, b is c)          # False False -> separate objects
print(type(a) == type(b))      # True -> same class
