# Day 33 - Best practices, one tiny demo each

# 1. Catch SPECIFIC exceptions - a bare except hides real bugs
def bad(values):
    try:
        return sum(values) / len(vallues)        # typo: NameError is silently swallowed
    except:
        return 0

def good(values):
    try:
        return sum(values) / len(values)
    except ZeroDivisionError:
        return 0

print("bare except hides the typo:", bad([1, 2, 3]), "(should be 2.0)")
print("specific except           :", good([1, 2, 3]), good([]))

# 2. Never silently ignore errors - at least report them
try:
    int("abc")
except ValueError as e:
    print("Reported (not ignored):", e)

# 3. finally for cleanup
f = open(__file__)
try:
    first_line = f.readline().strip()
finally:
    f.close()
print("File closed in finally:", f.closed)

# 7. Don't use exceptions instead of ordinary checks
data = {"a": 1}
value = data.get("b", 0)                         # simple and clear
print("dict.get instead of try/except KeyError:", value)
