# Day 31 - GATE: array operation complexity, shown by counting element moves
import time

def insert_beginning_shifts(n):
    return n                       # every one of the n elements moves right

def delete_beginning_shifts(n):
    return n - 1                   # the remaining n-1 elements move left

print(f"{'n':<10}{'insert@begin':<15}{'delete@begin':<15}{'append':<8}{'access'}")
for n in (10, 1000, 100000):
    print(f"{n:<10}{insert_beginning_shifts(n):<15}{delete_beginning_shifts(n):<15}{'0':<8}{'0 (O(1))'}")

# Real timing with Python's list (insert(0, x) vs append(x))
for n in (10_000, 100_000):
    a = list(range(n))
    t = time.perf_counter()
    for _ in range(1000):
        a.insert(0, -1)
    t_insert = time.perf_counter() - t

    a = list(range(n))
    t = time.perf_counter()
    for _ in range(1000):
        a.append(-1)
    t_append = time.perf_counter() - t
    print(f"n={n:<7} 1000 x insert(0): {t_insert:.5f}s | 1000 x append: {t_append:.5f}s")
