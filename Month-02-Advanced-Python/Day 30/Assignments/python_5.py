# Python 5: Multiple-inheritance example and its MRO
class A:
    def show(self):
        print("Class A")


class B(A):
    def show(self):
        print("Class B")
        super().show()          # next class in the MRO after B


class C(A):
    def show(self):
        print("Class C")
        super().show()          # next class in the MRO after C


class D(B, C):
    def show(self):
        print("Class D")
        super().show()


obj = D()
print("MRO list :", D.mro())
print("MRO names:", [c.__name__ for c in D.__mro__])
print()
obj.show()
# Output order is D, B, C, A: super() follows the MRO (not simply the "immediate parent"),
# so B's super().show() calls C, not A.

# A method found only in A is reached through the MRO
class E(B, C):
    pass

E().show()                      # E has no show(), so B.show runs, then C, then A
