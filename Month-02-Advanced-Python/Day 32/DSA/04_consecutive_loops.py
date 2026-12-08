# Day 32 - Two consecutive loops add (O(n)); nested loops multiply (O(n^2))
def consecutive(n):
    count = 0
    for i in range(n):
        count += 1
    for j in range(n):
        count += 1
    return count                  # n + n = 2n -> O(n)


def nested(n):
    count = 0
    for i in range(n):
        for j in range(n):
            count += 1
    return count                  # n * n -> O(n^2)


print(f"{'n':<8}{'consecutive (2n)':<19}{'nested (n^2)'}")
for n in (10, 100, 1000):
    print(f"{n:<8}{consecutive(n):<19}{nested(n)}")
