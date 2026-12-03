# Day 27 - GATE: predict the output (overriding)
class A:
    def show(self):
        print("Class A")


class B(A):
    def show(self):
        print("Class B")


obj = B()
obj.show()                     # Class B  (child overrides the parent's show())

A.show(obj)                    # Class A  (explicitly calling the parent's version)
super(B, obj).show()           # Class A  (same, using super)
