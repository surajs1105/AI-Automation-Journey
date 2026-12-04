# Day 28 - Modules and packages revision
import math
import math as m
from math import sqrt, factorial
import os
import sys
import tempfile

print(math.sqrt(25))                 # 5.0
print(m.pi, sqrt(36), factorial(5))

# Build a tiny package on the fly to show how imports work
with tempfile.TemporaryDirectory() as tmp:
    pkg = os.path.join(tmp, "student_management")
    os.mkdir(pkg)
    open(os.path.join(pkg, "__init__.py"), "w").close()          # marks it as a package
    with open(os.path.join(pkg, "marks.py"), "w") as f:
        f.write("def calculate_average(marks):\n    return sum(marks) / len(marks) if marks else 0\n")

    sys.path.insert(0, tmp)           # make the package importable
    from student_management.marks import calculate_average
    print("Average:", calculate_average([80, 90, 100]))
    sys.path.remove(tmp)
    for name in ("student_management", "student_management.marks"):
        sys.modules.pop(name, None)

# NOTE: inside a package, `from student import Student` only works when you run the
# program from INSIDE that folder. From the project root, use the package path:
#   from student_management.student import Student
