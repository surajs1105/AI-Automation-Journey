# Day 26 - Encapsulation: data + controlled access
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance          # private-style (name-mangled)

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def get_balance(self):
        return self.__balance


account = BankAccount(5000)
account.deposit(2000)
print(account.get_balance())              # 7000

# Naming conventions:  name (public) | _name (protected by convention) | __name (mangled)
try:
    print(account.__balance)              # direct access fails
except AttributeError as e:
    print("AttributeError:", e)

# Not absolute security: Python renames it to _ClassName__name
print("Mangled name still reachable:", account._BankAccount__balance)
