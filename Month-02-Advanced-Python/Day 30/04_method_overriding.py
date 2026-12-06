# Day 30 - D. Method overriding
class Animal:
    def sound(self):
        print("Animal makes sound")


class Dog(Animal):
    def sound(self):                   # overrides Animal.sound
        print("Dog barks")


d = Dog()
d.sound()                              # child's version runs

Animal.sound(d)                        # parent's version, called explicitly
super(Dog, d).sound()                  # same, via super
