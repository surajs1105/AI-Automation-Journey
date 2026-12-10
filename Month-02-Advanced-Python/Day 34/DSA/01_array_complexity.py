# Day 34 - GATE: array operation complexity, shown by counting element shifts
print(f"{'n':<10}{'insert@end':<13}{'insert@begin':<15}{'delete@begin':<15}{'access'}")
for n in (10, 1000, 100000):
    print(f"{n:<10}{'0 shifts':<13}{n:<15}{n - 1:<15}{'O(1)'}")
print("\nInsert at end (dynamic array): O(1) amortized | at beginning: O(n)")
