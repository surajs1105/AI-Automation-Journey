# Day 41 - Writing and reading a file using with
with open("student.txt", "w") as file:
    file.write("Name: Suraj\n")
    file.write("Branch: Computer Science\n")
    file.write("Course: M.Tech")

with open("student.txt", "r") as file:
    content = file.read()
print(content)
