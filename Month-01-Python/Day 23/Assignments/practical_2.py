# Practical 2: Handle FileNotFoundError while reading a file
def read_file(filename):
    try:
        with open(filename, "r") as file:
            return file.read()
    except FileNotFoundError:
        print(f"Error: '{filename}' does not exist.")
    except PermissionError:
        print(f"Error: no permission to read '{filename}'.")
    return None


with open("exists.txt", "w") as f:
    f.write("Hello from exists.txt\n")

print(read_file("exists.txt"))
read_file("missing.txt")
