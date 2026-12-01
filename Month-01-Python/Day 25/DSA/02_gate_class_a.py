# Day 25 - Quick GATE concept
class A:
    def show(self):
        print("Hello")


obj = A()
obj.show()

# 1. What is A?        -> a class (blueprint)
# 2. What is obj?      -> an object (instance) of class A
# 3. What is show()?   -> an instance method of A
# 4. Why is self used? -> it refers to the object calling the method;
#                         Python passes obj automatically as the first argument.
print(type(A), type(obj), obj.__class__.__name__)
print(A.show)           # a plain function stored on the class
print(obj.show)         # a bound method: self is already attached to obj
