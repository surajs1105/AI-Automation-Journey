# Python 4: Method overriding using Animal, Dog and Cat
class Animal:
    def __init__(self, name):
        self.name = name

    def sound(self):
        print(f"{self.name} makes a sound")


class Dog(Animal):
    def sound(self):
        print(f"{self.name} barks")


class Cat(Animal):
    def sound(self):
        print(f"{self.name} meows")


for animal in (Animal("Generic animal"), Dog("Bruno"), Cat("Kitty")):
    animal.sound()          # same call, different behaviour (polymorphism)
