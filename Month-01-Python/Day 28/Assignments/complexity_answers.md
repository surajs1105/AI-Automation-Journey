# Day 28 - Time Complexity Challenge

| Q | Code | Iterations | Complexity |
|---|---|---|---|
| 1 | `for i in range(n)` | n | **O(n)** |
| 2 | two nested loops, each n | n x n | **O(n^2)** |
| 3 | `i = 1; while i < n: i *= 2` | log2(n) | **O(log n)** |
| 4 | `for i in range(n): for j in range(10)` | 10n | **O(n)** |
| 5 | `i = n; while i > 1: i //= 2` | log2(n) | **O(log n)** |

**Q1** One loop of n iterations, constant work per iteration: O(n).

**Q2** For each of the n values of `i`, the inner loop runs n times: n x n = n^2.

**Q3** i takes 1, 2, 4, 8, ... 2^k and stops when 2^k >= n, so k = log2(n).

**Q4** Two loops, but the inner one is a fixed 10 iterations: total 10n. Constants are
dropped, so O(n), not O(n^2). Always count iterations, not loops.

**Q5** n, n/2, n/4, ... 1: halving takes log2(n) steps. Doubling up (Q3) and halving
down (Q5) are both O(log n).

Verified by counting in `../DSA/02_complexity_challenge.py`
(for n = 1024: Q1 = 1024, Q2 = 1,048,576, Q3 = Q5 = 10, Q4 = 10,240).
