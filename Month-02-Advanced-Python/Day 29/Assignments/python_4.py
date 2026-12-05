# Python 4: Instance, class and static methods
class Demo:
    college = "DYPTU"

    def __init__(self, name):
        self.name = name

    def instance_method(self):                 # works with object data
        print(f"{self.name} studies at {self.college}")

    @classmethod
    def class_method(cls):                     # works with class data
        print("College (class method):", cls.college)

    @classmethod
    def change_college(cls, new_name):
        cls.college = new_name

    @staticmethod
    def add(a, b):                             # utility: no self / cls
        return a + b


d = Demo("Amit")
d.instance_method()
Demo.class_method()
Demo.change_college("New College")
d.instance_method()
print("add(10, 20) =", Demo.add(10, 20))
