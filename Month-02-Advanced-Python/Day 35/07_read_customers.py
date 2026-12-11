# Day 35 - Real-world example: process a large file one line at a time
import os
import tempfile


def read_customers(filename):
    with open(filename, "r") as file:
        for line in file:
            yield line.strip()               # one line at a time, never the whole file


with tempfile.TemporaryDirectory() as tmp:
    path = os.path.join(tmp, "customers.txt")
    with open(path, "w") as f:
        f.write("Amit\nRahul\nSneha\nPriya\n")

    for customer in read_customers(path):
        print("Processing:", customer)
