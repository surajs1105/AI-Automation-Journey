# Python 1: College class with a class variable and a class method to change it
class College:
    college_name = "DYP University"          # class variable

    @classmethod
    def change_college_name(cls, new_name):
        cls.college_name = new_name

    @classmethod
    def show(cls):
        print("College:", cls.college_name)


College.show()
College.change_college_name("Shivaji University")
College.show()

c1, c2 = College(), College()
print("Both objects see:", c1.college_name, "|", c2.college_name)
