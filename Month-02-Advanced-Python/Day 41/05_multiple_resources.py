# Day 41 - Managing several resources in one with statement
with open("input.txt", "w") as f:                       # prepare a source file
    f.write("Line 1\nLine 2\nLine 3\n")

with open("input.txt", "r") as source, \
     open("output.txt", "w") as destination:
    content = source.read()
    destination.write(content)

print("Both closed:", source.closed, destination.closed)
with open("output.txt") as f:
    print(f.read())
