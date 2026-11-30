# Importing greeter does NOT run greet() automatically,
# because greeter's __name__ is "greeter", not "__main__".
import greeter

print("main.py imported greeter without greet() running.")
greeter.greet()          # call it explicitly
