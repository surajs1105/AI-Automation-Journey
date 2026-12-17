# Python 3: Copy input.txt into output.txt using a context manager
import os

if not os.path.exists("input.txt"):                     # sample source so the script runs
    with open("input.txt", "w") as f:
        f.write("ASCEND 365\nContext managers\nDay 41\n")

try:
    with open("input.txt", "r") as source, \
         open("output.txt", "w") as destination:
        content = source.read()
        destination.write(content)
    print("Copied", len(content), "characters")
except FileNotFoundError:
    print("input.txt not found")

with open("output.txt") as f:
    print("output.txt now contains:\n" + f.read())
