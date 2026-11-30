# Day 24 - GATE: how Python's import system works
import sys
import math
import importlib

# sys.path: the list of locations Python searches for modules, in order
print("First 3 entries of sys.path:")
for p in sys.path[:3]:
    print("  ", p)

# A module is an object with attributes
print("\nmath.__name__ :", math.__name__)
print("'sqrt' in dir(math):", "sqrt" in dir(math))

# Modules are cached in sys.modules: a second import does NOT re-run the code
print("\n'math' already loaded:", "math" in sys.modules)

import tempfile, os
with tempfile.TemporaryDirectory() as tmp:
    with open(os.path.join(tmp, "noisy.py"), "w") as f:
        f.write('print("noisy.py is executing")\nVALUE = 42\n')
    sys.path.insert(0, tmp)
    import noisy                  # runs the module body once
    import noisy                  # cached: no second print
    print("noisy.VALUE =", noisy.VALUE)
    importlib.reload(noisy)       # forces it to run again
    sys.path.remove(tmp)
    del sys.modules["noisy"]
