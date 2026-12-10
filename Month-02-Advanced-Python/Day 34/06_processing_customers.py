# Day 34 - Real-world example: process records one by one
customers = ["Amit", "Rahul", "Sneha", "Priya"]
customer_iterator = iter(customers)

try:
    while True:
        customer = next(customer_iterator)
        print("Processing:", customer)
except StopIteration:
    print("All customers processed")


# Processing a file line by line also uses an iterator (memory-friendly)
import os, tempfile
with tempfile.TemporaryDirectory() as tmp:
    path = os.path.join(tmp, "records.txt")
    with open(path, "w") as f:
        f.write("101,Amit\n102,Rahul\n103,Sneha\n")
    with open(path) as f:                    # a file object is its own iterator
        print("file is an iterator:", iter(f) is f)
        for line in f:                       # one line at a time, not the whole file
            roll, name = line.strip().split(",")
            print("Record:", roll, name)
