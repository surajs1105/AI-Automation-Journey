# Day 42 - Revision of Day 39: *args and **kwargs
def student_details(*args, **kwargs):
    print(args)
    print(kwargs)


student_details("Suraj", "CSE", age=24, city="Kolhapur")

# Unpacking when calling
def add(a, b, c):
    return a + b + c


print(add(*[1, 2, 3]))
print(student_details(*("A", "B"), **{"x": 1}))
