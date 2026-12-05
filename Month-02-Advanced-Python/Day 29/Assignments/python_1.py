# Python 1: A class with three attributes and two methods
class Book:
    def __init__(self, title, author, price):       # three attributes
        self.title = title
        self.author = author
        self.price = price

    def display(self):                              # method 1
        print(f"'{self.title}' by {self.author} - Rs. {self.price}")

    def discounted_price(self, percent):            # method 2
        return self.price - self.price * percent / 100


b = Book("Python Basics", "A. Sharma", 500)
b.display()
print("Price after 20% discount:", b.discounted_price(20))
