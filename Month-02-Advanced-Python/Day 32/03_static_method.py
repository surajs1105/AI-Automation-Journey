# Day 32 - Static method: no self, no cls
class Calculator:
    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def multiply(a, b):
        return a * b


print(Calculator.add(10, 20))
print(Calculator.multiply(5, 4))

c = Calculator()
print(c.add(1, 2))                  # also callable through an object
