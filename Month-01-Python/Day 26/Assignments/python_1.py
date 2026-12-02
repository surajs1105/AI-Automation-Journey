# Python 1: BankAccount class using encapsulation
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.__balance:
            raise ValueError("Insufficient balance")
        self.__balance -= amount

    def get_balance(self):
        return self.__balance


acc = BankAccount("Suraj", 5000)
acc.deposit(2000)
print("After deposit :", acc.get_balance())
acc.withdraw(1500)
print("After withdraw:", acc.get_balance())

for bad in (lambda: acc.withdraw(100000), lambda: acc.deposit(-50)):
    try:
        bad()
    except ValueError as e:
        print("Error:", e)

try:
    acc.__balance = 999999                       # does NOT change the real balance
    print("Real balance still:", acc.get_balance())
    print(acc.__balance)                         # this is just a new, unrelated attribute
except AttributeError as e:
    print(e)
