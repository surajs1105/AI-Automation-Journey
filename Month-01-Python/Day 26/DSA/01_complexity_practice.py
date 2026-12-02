# Day 26 - Time complexity: dependent nested loop and doubling loop
for n in (8, 16, 64, 1000):
    # for i in range(n): for j in range(i): -> n(n-1)/2 -> O(n^2)
    count = 0
    for i in range(n):
        for j in range(i):
            count += 1

    # i = 1; while i < n: i = i * 2 -> log2(n) iterations -> O(log n)
    steps, i = 0, 1
    while i < n:
        i = i * 2
        steps += 1

    print(f"n={n:<5} nested={count:<7} n(n-1)/2={n*(n-1)//2:<7} doubling steps={steps}")

# Problem 3 (assignment): outer loop n, inner doubling loop log n -> O(n log n)
print()
for n in (8, 64, 1024):
    count = 0
    for i in range(n):
        j = 1
        while j < n:
            j = j * 2
            count += 1
    print(f"n={n:<5} operations={count:<7} n*log2(n)={n * n.bit_length() - n}")
