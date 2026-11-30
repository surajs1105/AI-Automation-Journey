# Day 24 - GATE CS: Modular Programming

## Explain modular programming and its advantages
Modular programming divides a large program into smaller, independent modules, each with
one clear responsibility (e.g. `student.py` for student operations, `marks.py` for
marks logic). Modules communicate through well-defined interfaces (functions/classes).

Advantages:
- **Reusability** - write once, import anywhere (`import math`).
- **Easy debugging and testing** - a bug is isolated to one module; each module can be
  tested separately.
- **Better organisation / readability** - related code stays together.
- **Easy maintenance** - change one module without rewriting the rest.
- **Team collaboration** - different people work on different modules.
- **Namespace separation** - avoids name clashes (`calculator.add` vs `numbers.add`).

## Differentiate module, package and library
| Term | Meaning | Example |
|---|---|---|
| Module | A single Python file with functions, classes, variables | `calculator.py`, `math` |
| Package | A directory of related modules (usually with `__init__.py`), may contain sub-packages | `student_management/` |
| Library | A reusable collection of modules and packages providing functionality | Python Standard Library, NumPy |

Module = file; Package = organised collection of modules; Library = a bigger collection
of packages/modules distributed for reuse.

## Complexity problems
**Sequential loops (add):**
```python
for i in range(n): print(i)     # O(n)
for j in range(n): print(j)     # O(n)
```
Total = n + n = 2n -> **O(n)** (constants are dropped).

**Nested loops (multiply):**
```python
for i in range(n):
    for j in range(n):
        print(i, j)
```
Inner loop runs n times for each of the n outer iterations: n x n = n^2 -> **O(n^2)**.

(See `DSA/02_complexity_loops.py`: for n = 1000, sequential = 2000 operations but
nested = 1,000,000.)
