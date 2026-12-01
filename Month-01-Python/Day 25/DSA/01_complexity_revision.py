# Day 25 - Time complexity revision: single loop vs nested loops
def single_loop(n):
    count = 0
    for i in range(n):
        count += 1
    return count               # n -> O(n)


def nested_loops(n):
    count = 0
    for i in range(n):
        for j in range(n):
            count += 1
    return count               # n * n -> O(n^2)


print(f"{'n':<8}{'single':<10}{'nested':<10}")
for n in (10, 100, 1000):
    print(f"{n:<8}{single_loop(n):<10}{nested_loops(n):<10}")
