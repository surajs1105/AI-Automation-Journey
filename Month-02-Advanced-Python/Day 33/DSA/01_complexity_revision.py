# Day 33 - Complexity revision: count operations for each class
import math

print(f"{'n':<8}{'O(1)':<7}{'O(log n)':<10}{'O(n)':<8}{'O(n log n)':<12}{'O(n^2)'}")
for n in (8, 64, 1024):
    log_n = int(math.log2(n))
    print(f"{n:<8}{1:<7}{log_n:<10}{n:<8}{n * log_n:<12}{n * n}")

print("\nExamples: O(1) array index | O(log n) binary search | O(n) linear search")
print("          O(n log n) merge sort | O(n^2) bubble sort")
