# Python 2: Calculator class with static methods
class Calculator:
    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def subtract(a, b):
        return a - b

    @staticmethod
    def multiply(a, b):
        return a * b


print("10 + 5 =", Calculator.add(10, 5))
print("10 - 5 =", Calculator.subtract(10, 5))
print("10 * 5 =", Calculator.multiply(10, 5))
# No object needed: the methods use neither self nor cls.
