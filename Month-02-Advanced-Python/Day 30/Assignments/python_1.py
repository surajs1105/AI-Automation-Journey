# Python 1: Parent class Animal and child class Dog
class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating")


class Dog(Animal):
    def bark(self):
        print(f"{self.name} is barking")


d = Dog("Bruno")
d.eat()          # inherited
d.bark()         # own method
