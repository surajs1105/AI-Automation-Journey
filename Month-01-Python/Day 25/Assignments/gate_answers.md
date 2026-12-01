# Day 25 - GATE CS: OOP Fundamentals

## Difference between class and object
| Class | Object |
|---|---|
| Blueprint / template that defines attributes and methods | A concrete instance created from a class |
| Defined once with `class Student:` | Created many times with `s1 = Student(...)` |
| Does not hold per-student data itself (apart from class attributes) | Holds its own data (instance variables) |
| Logical entity | Occupies memory at runtime |
| Example: the plan of a house | Example: an actual house built from the plan |

One class can create unlimited objects; each has its own state (`s1.name != s2.name`).

## Encapsulation, abstraction, inheritance and polymorphism

**1. Encapsulation** - bundling data (attributes) and the methods that work on it into one
unit (a class), and controlling access to the data.
```python
class Student:
    def __init__(self, marks):
        self._marks = marks            # internal data
    def get_marks(self):               # controlled access
        return self._marks
```

**2. Abstraction** - hiding implementation details and exposing only what is necessary.
You call `list.sort()` without knowing how it sorts; you call `student.calculate_percentage()`
without caring how.

**3. Inheritance** - creating a new class (child) from an existing class (parent), reusing
and extending its behaviour.
```python
class Person:
    def __init__(self, name): self.name = name
class Student(Person):                 # Student inherits from Person
    def __init__(self, name, roll_no):
        super().__init__(name)
        self.roll_no = roll_no
```

**4. Polymorphism** - the same interface behaves differently for different types.
```python
class Dog:
    def speak(self): print("Woof")
class Cat:
    def speak(self): print("Meow")
for animal in (Dog(), Cat()):
    animal.speak()                     # same call, different behaviour
```
(`len()` works on lists, strings and dictionaries - another example.)

## Quick GATE concept (class A)
1. `A` is a **class**.
2. `obj` is an **object (instance)** of A.
3. `show()` is an **instance method** of A.
4. `self` refers to the **current object**; Python passes it automatically, so
   `obj.show()` works like `A.show(obj)`.
