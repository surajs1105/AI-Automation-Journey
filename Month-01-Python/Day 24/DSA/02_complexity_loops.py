# Day 24 - Time complexity: sequential loops ADD, nested loops MULTIPLY
def sequential(n):
    count = 0
    for i in range(n):
        count += 1
    for j in range(n):
        count += 1
    return count               # n + n = 2n -> O(n)


def nested(n):
    count = 0
    for i in range(n):
        for j in range(n):
            count += 1
    return count               # n * n -> O(n^2)


print(f"{'n':<6}{'sequential':<12}{'nested':<10}")
for n in (10, 100, 1000):
    print(f"{n:<6}{sequential(n):<12}{nested(n):<10}")
