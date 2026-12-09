# Day 33 - Custom exception (inherit from Exception)
class InsufficientBalanceError(Exception):
    pass


def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientBalanceError("Insufficient account balance")
    return balance - amount


try:
    remaining = withdraw(5000, 7000)
    print("Remaining balance:", remaining)
except InsufficientBalanceError as error:
    print(error)

print("Valid withdrawal:", withdraw(5000, 2000))
