# Day 30 - E. Method Resolution Order (MRO)
class A:
    def show(self):
        print("Class A")


class B(A):
    def show(self):
        print("Class B")


class C(A):
    def show(self):
        print("Class C")


class D(B, C):
    pass


obj = D()
obj.show()                                    # Class B (found first in the MRO)

print(D.mro())                                # list of classes
print(D.__mro__)                              # tuple of classes
print([cls.__name__ for cls in D.mro()])      # ['D', 'B', 'C', 'A', 'object']
# Python computes the MRO with C3 linearization.
# super() follows the MRO, not just the immediate parent.
