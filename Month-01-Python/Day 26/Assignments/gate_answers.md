# Day 26 - GATE CS Answers

## Explain all four pillars of OOP with examples

### 1. Encapsulation - bundle data and methods, control access to data
```python
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance          # hidden behind name mangling
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount      # only valid changes allowed
    def get_balance(self):
        return self.__balance
```
Data is changed only through controlled methods. Python's `__name` is name mangling
(`_BankAccount__balance`), not absolute security.

### 2. Inheritance - reuse code from another class
```python
class Employee:
    def display(self): ...
class Teacher(Employee):                  # Teacher reuses display()
    def teach(self): ...
```
Types: single, multiple, multilevel, hierarchical, hybrid. `super()` calls the parent.

### 3. Polymorphism - one interface, different behaviours
```python
class Dog(Animal):
    def sound(self): print("Dog barks")
class Cat(Animal):
    def sound(self): print("Cat meows")
```
`animal.sound()` behaves differently per object (method overriding = runtime polymorphism).
Duck typing is another form: any object with `open()` works in `open_file(file)`.

### 4. Abstraction - hide implementation, expose essentials
```python
from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self): ...
class Rectangle(Shape):
    def area(self): return self.length * self.width
```
Users call `area()` without caring how. `Shape()` cannot be instantiated while abstract
methods remain unimplemented.

| Pillar | Purpose |
|---|---|
| Encapsulation | Bundle and control access to data |
| Abstraction | Hide implementation details |
| Inheritance | Reuse existing code |
| Polymorphism | Support different behaviours through one interface |

Encapsulation is not the same as abstraction: encapsulation protects data inside a class;
abstraction hides complexity behind an interface.

---

## Solve 3 time-complexity problems

**Problem 1 - dependent nested loop**
```python
for i in range(n):
    for j in range(i):
        print(i, j)
```
Inner loop runs 0, 1, ..., n-1 times: total = n(n-1)/2 -> **O(n^2)**.

**Problem 2 - logarithmic (doubling) loop**
```python
i = 1
while i < n:
    i = i * 2
```
i = 1, 2, 4, ... 2^k; stops when 2^k >= n, so about log2(n) iterations -> **O(log n)**.

**Problem 3 - nested loop with a logarithmic inner loop**
```python
for i in range(n):
    j = 1
    while j < n:
        j = j * 2
```
Outer loop: n times. Inner loop: log n times for each. Total = n x log n -> **O(n log n)**.
(This is the same pattern as merge sort's work: log n levels, n work per level.)
