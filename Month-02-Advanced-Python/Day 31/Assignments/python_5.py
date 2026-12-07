# Python 5: BankAccount that prevents invalid withdrawals
class BankAccount:
    def __init__(self, owner, balance=0):
        if balance < 0:
            raise ValueError("Opening balance cannot be negative")
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid deposit: amount must be positive")
            return False
        self.__balance += amount
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal: amount must be positive")
            return False
        if amount > self.__balance:
            print(f"Invalid withdrawal: insufficient balance (available {self.__balance})")
            return False
        self.__balance -= amount
        return True

    @property
    def balance(self):                   # read-only: cannot be assigned from outside
        return self.__balance


acc = BankAccount("Suraj", 5000)
acc.deposit(2000)
acc.withdraw(1000)
print("Balance:", acc.balance)           # 6000

acc.withdraw(100000)                     # too much
acc.withdraw(0)                          # zero
acc.withdraw(-50)                        # negative
print("Balance after invalid attempts:", acc.balance)

try:
    acc.balance = 999999                 # cannot bypass the rules
except AttributeError as e:
    print("AttributeError:", e)
