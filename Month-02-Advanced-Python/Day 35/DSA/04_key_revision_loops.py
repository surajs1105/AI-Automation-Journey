# Day 35 - Key revision: consecutive vs nested loops
print(f"{'n':<6}{'consecutive (2n)':<19}{'2 nested (n^2)':<17}{'3 nested (n^3)'}")
for n in (5, 10, 20):
    consecutive = 0
    for i in range(n):
        consecutive += 1
    for j in range(n):
        consecutive += 1

    two = 0
    for i in range(n):
        for j in range(n):
            two += 1

    three = 0
    for i in range(n):
        for j in range(n):
            for k in range(n):
                three += 1

    print(f"{n:<6}{consecutive:<19}{two:<17}{three}")
