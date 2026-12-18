# Day 42 - Revision of Day 41: context managers
from contextlib import contextmanager

with open("student.txt", "w") as file:
    file.write("Welcome to ASCEND 365")
print("File closed automatically:", file.closed)


class Resource:
    def __enter__(self):                       # setup
        print("setup")
        return self

    def __exit__(self, exc_type, exc, tb):     # cleanup
        print("cleanup")


with Resource():
    print("inside")


@contextmanager
def tracker(name):
    print("start", name)
    try:
        yield
    finally:
        print("end", name)


with tracker("task"):
    print("working")
