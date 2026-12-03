# Day 27 - Time complexity: count iterations, not just loops
for n in (16, 64, 256):
    c1 = 0
    for i in range(n):                       # Example 1: O(n)
        c1 += 1

    c2 = 0
    for i in range(n):                       # Example 2: O(n^2)
        for j in range(n):
            c2 += 1

    c3, i = 0, n
    while i > 1:                             # Example 3: O(log n)
        i = i // 2
        c3 += 1

    c4 = 0
    for i in range(n):                       # Example 4: O(n), inner loop fixed at 5
        for j in range(5):
            c4 += 1

    print(f"n={n:<4} Ex1={c1:<4} Ex2={c2:<6} Ex3={c3:<2} Ex4={c4}")
