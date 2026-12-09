# DSA 4: Difference between O(n) and O(n^2) using a practical example
#
# Task: "Does this list of roll numbers contain a duplicate?"
#   O(n^2): compare every pair (nested loops)
#   O(n)  : remember what you have seen in a set (one pass)
#
# Real-life analogy: finding duplicates among 1000 students.
#   - Comparing every student with every other student: ~500,000 comparisons.
#   - Writing each roll number on a board and checking the board: ~1,000 checks.
import time


def has_duplicate_quadratic(nums):
    comparisons = 0
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            comparisons += 1
            if nums[i] == nums[j]:
                return True, comparisons
    return False, comparisons


def has_duplicate_linear(nums):
    seen, checks = set(), 0
    for x in nums:
        checks += 1
        if x in seen:                 # set lookup is O(1) on average
            return True, checks
        seen.add(x)
    return False, checks


print(f"{'n':<8}{'O(n^2) comparisons':<22}{'O(n) checks':<14}")
for n in (10, 100, 1000, 3000):
    data = list(range(n))            # no duplicates = worst case for both
    _, q = has_duplicate_quadratic(data)
    _, l = has_duplicate_linear(data)
    print(f"{n:<8}{q:<22}{l:<14}")

n = 3000
data = list(range(n))
t = time.perf_counter(); has_duplicate_quadratic(data); tq = time.perf_counter() - t
t = time.perf_counter(); has_duplicate_linear(data);    tl = time.perf_counter() - t
print(f"\nTime for n={n}: O(n^2) = {tq:.4f}s | O(n) = {tl:.6f}s")
print("When n grows 10x, O(n) work grows 10x but O(n^2) work grows 100x.")
