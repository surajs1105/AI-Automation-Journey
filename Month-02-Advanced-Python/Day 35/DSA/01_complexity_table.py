# Day 35 - GATE weekly revision: complexity table
rows = [
    ("Linear Search",           "O(1)",       "O(n)",       "O(n)"),
    ("Binary Search",           "O(1)",       "O(log n)",   "O(log n)"),
    ("Bubble Sort (optimized)", "O(n)",       "O(n^2)",     "O(n^2)"),
    ("Selection Sort",          "O(n^2)",     "O(n^2)",     "O(n^2)"),
    ("Insertion Sort",          "O(n)",       "O(n^2)",     "O(n^2)"),
    ("Merge Sort",              "O(n log n)", "O(n log n)", "O(n log n)"),
    ("Quick Sort",              "O(n log n)", "O(n log n)", "O(n^2)"),
]
print(f"{'Algorithm':<26}{'Best':<13}{'Average':<13}{'Worst'}")
print("-" * 62)
for r in rows:
    print(f"{r[0]:<26}{r[1]:<13}{r[2]:<13}{r[3]}")
