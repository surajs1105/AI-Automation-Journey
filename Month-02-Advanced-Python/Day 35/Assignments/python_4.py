# Python 4: Generator that reads a text file one line at a time
import os
import tempfile


def read_lines(filename):
    try:
        with open(filename, "r") as file:
            for line_number, line in enumerate(file, start=1):
                yield line_number, line.rstrip("\n")
    except FileNotFoundError:
        print(f"File not found: {filename}")


with tempfile.TemporaryDirectory() as tmp:
    path = os.path.join(tmp, "notes.txt")
    with open(path, "w") as f:
        f.write("Generators produce values one at a time.\n")
        f.write("yield pauses the function.\n")
        f.write("The file is never loaded completely into memory.\n")

    gen = read_lines(path)
    print("Generator created, nothing read yet:", gen)
    for number, line in gen:
        print(f"Line {number}: {line}")

    for _ in read_lines(os.path.join(tmp, "missing.txt")):
        pass
