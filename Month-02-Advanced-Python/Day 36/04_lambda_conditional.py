# Day 36 - Lambda with a conditional expression:  value_if_true if condition else value_if_false
check = lambda n: "Even" if n % 2 == 0 else "Odd"
print(check(10))
print(check(7))

greater = lambda a, b: a if a > b else b
print(greater(50, 30))

grade = lambda m: "A" if m >= 80 else "B" if m >= 60 else "C" if m >= 40 else "Fail"
print([grade(m) for m in (95, 70, 45, 30)])
