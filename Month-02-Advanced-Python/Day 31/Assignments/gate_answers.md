# Day 31 - GATE: Why is binary search O(log n)?

Binary search works on a **sorted** array. It compares the target with the middle element
and then discards half of the remaining elements:

- target == middle -> found
- target > middle -> keep only the right half
- target < middle -> keep only the left half

The number of candidates shrinks like this:

```
n -> n/2 -> n/4 -> n/8 -> ... -> 1
```

After k comparisons about n / 2^k elements remain. The search ends when n / 2^k <= 1,
i.e. 2^k >= n, so **k = log2(n)** (the maximum number of comparisons is floor(log2 n) + 1).
Each comparison does constant work, so the total is **O(log n)**.

| n | max comparisons |
|---|---|
| 8 | 4 |
| 1,000 | 10 |
| 1,000,000 | 20 |
| 1,000,000,000 | 30 |

Doubling the input adds only **one** more comparison. Linear search needs n.

Requirements: the array must be sorted and must allow O(1) random access by index
(so a linked list does not benefit from binary search).

Best case O(1) (target is the middle element); average and worst case O(log n).
