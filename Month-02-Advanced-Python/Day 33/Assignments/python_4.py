# Python 4: Custom exception InvalidAgeError
class InvalidAgeError(Exception):
    def __init__(self, age, message="Age must be between 0 and 120"):
        self.age = age
        super().__init__(f"{message} (got {age})")


def set_age(age):
    if not isinstance(age, int):
        raise TypeError("Age must be an integer")
    if age < 0 or age > 120:
        raise InvalidAgeError(age)
    return age


for value in (25, -3, 150, "twenty"):
    try:
        print("Valid age:", set_age(value))
    except InvalidAgeError as e:
        print("InvalidAgeError:", e)
    except TypeError as e:
        print("TypeError:", e)
