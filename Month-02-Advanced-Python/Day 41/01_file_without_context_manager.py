# Day 41 - File handling WITHOUT a context manager (manual close)
file = open("student.txt", "w")
file.write("Welcome to ASCEND 365")
file.close()                           # easy to forget, and skipped if an error occurs before it

print("closed:", file.closed)

# The problem: if an exception happens before close(), the file stays open until
# Python cleans it up - not at a predictable point.
file = open("student.txt", "w")
try:
    file.write("data")
    raise ValueError("Something went wrong")     # close() below is never reached
    file.close()
except ValueError:
    print("Exception occurred; file closed?", file.closed)    # False
file.close()                           # we have to clean up by hand
