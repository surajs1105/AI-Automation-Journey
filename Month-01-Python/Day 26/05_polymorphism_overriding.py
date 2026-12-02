# Day 26 - Polymorphism: method overriding
class Animal:
    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):
    def sound(self):
        print("Dog barks")


class Cat(Animal):
    def sound(self):
        print("Cat meows")


a1 = Dog()
a2 = Cat()
a1.sound()
a2.sound()

# Same call, different behaviour
for animal in (Animal(), Dog(), Cat()):
    animal.sound()
