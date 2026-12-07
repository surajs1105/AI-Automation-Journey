# Day 31 - Practical example: BankAccount
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Invalid withdrawal")

    def show_balance(self):
        print("Balance:", self.__balance)


account = BankAccount(5000)
account.deposit(2000)
account.withdraw(1000)
account.show_balance()                   # Balance: 6000

account.withdraw(100000)                 # Invalid withdrawal
account.withdraw(-50)                    # Invalid withdrawal
account.show_balance()                   # unchanged: 6000
