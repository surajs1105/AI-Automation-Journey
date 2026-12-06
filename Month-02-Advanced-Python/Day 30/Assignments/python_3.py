# Python 3: Multiple inheritance
class Father:
    def skills(self):
        print("Father: driving, cooking")


class Mother:
    def talents(self):
        print("Mother: painting, singing")


class Child(Father, Mother):
    def hobbies(self):
        print("Child: cricket")


c = Child()
c.skills()          # from Father
c.talents()         # from Mother
c.hobbies()         # own
print("Parents:", [b.__name__ for b in Child.__bases__])
