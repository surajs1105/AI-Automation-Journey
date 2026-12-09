# Python 5: Bank Account that raises a custom exception when withdrawal exceeds the balance
class InsufficientBalanceError(Exception):
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        super().__init__(f"Cannot withdraw {amount}: balance is only {balance} "
                         f"(short by {amount - balance})")


class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")
        if amount > self.__balance:
            raise InsufficientBalanceError(self.__balance, amount)
        self.__balance -= amount

    @property
    def balance(self):
        return self.__balance


acc = BankAccount("Suraj", 5000)
acc.withdraw(2000)
print("Balance after withdrawing 2000:", acc.balance)

try:
    acc.withdraw(7000)
except InsufficientBalanceError as e:
    print("Error:", e)
finally:
    print("Final balance:", acc.balance)
