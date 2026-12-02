# Day 26 - Polymorphism via duck typing:
# "If it has the method we need, we can use it" - no common parent required.
class PDF:
    def open(self):
        print("Opening PDF")


class Word:
    def open(self):
        print("Opening Word document")


def open_file(file):
    file.open()


open_file(PDF())
open_file(Word())
