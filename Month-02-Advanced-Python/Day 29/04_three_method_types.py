# Day 29 - D. Instance, class and static methods
class Demo:
    college = "DYPTU"

    def instance_method(self):          # self -> object data
        print(self.college)

    @classmethod
    def class_method(cls):              # cls -> class data
        print(cls.college)

    @staticmethod
    def add(a, b):                      # no self / cls -> utility
        return a + b


d = Demo()
d.instance_method()
Demo.class_method()
print(Demo.add(10, 20))
