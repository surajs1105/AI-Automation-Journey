# Day 30 - A. What is inheritance?
class Animal:                      # parent / base class
    def eat(self):
        print("Animal is eating")


class Dog(Animal):                 # child / derived class
    def bark(self):
        print("Dog is barking")


d = Dog()
d.eat()                            # inherited from Animal
d.bark()
print("Dog is an Animal:", isinstance(d, Animal))
