# Day 31 - Types of access: public, protected (convention), private (name-mangled)
class Demo:
    def __init__(self):
        self.name = "public"             # public
        self._internal = "protected"     # protected by convention (single underscore)
        self.__secret = "private"        # private-style (double underscore -> name mangling)

    def reveal(self):
        return self.__secret             # inside the class: normal access


d = Demo()
print(d.name)                            # fine
print(d._internal)                       # works, but by convention "internal use only"
print(d.reveal())

try:
    print(d.__secret)                    # AttributeError: name was mangled
except AttributeError as e:
    print("AttributeError:", e)

print(d._Demo__secret)                   # still reachable: mangling is NOT absolute security
print([a for a in vars(d)])              # ['name', '_internal', '_Demo__secret']
