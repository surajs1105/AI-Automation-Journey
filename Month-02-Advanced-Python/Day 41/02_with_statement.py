# Day 41 - The with statement closes the file automatically
with open("student.txt", "w") as file:
    file.write("Welcome to ASCEND 365")
    print("Inside the block, closed?", file.closed)      # False

print("After the block, closed?", file.closed)           # True
print("File operation completed")
