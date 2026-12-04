# Day 28 - Time Complexity Challenge (Q1-Q5), verified by counting iterations
for n in (16, 64, 256, 1024):
    q1 = 0
    for i in range(n):                       # Q1  O(n)
        q1 += 1

    q2 = 0
    for i in range(n):                       # Q2  O(n^2)
        for j in range(n):
            q2 += 1

    q3, i = 0, 1
    while i < n:                             # Q3  O(log n)
        i *= 2
        q3 += 1

    q4 = 0
    for i in range(n):                       # Q4  O(n) - inner loop fixed at 10
        for j in range(10):
            q4 += 1

    q5, i = 0, n
    while i > 1:                             # Q5  O(log n)
        i //= 2
        q5 += 1

    print(f"n={n:<5} Q1={q1:<5} Q2={q2:<8} Q3={q3:<3} Q4={q4:<6} Q5={q5}")
