# Day 29 - GATE Practice: Arrays

## Explain array indexing and traversal

**Array:** a collection of elements of the same kind stored in **contiguous memory
locations**, accessed by position.

**Indexing:** each element has an index, starting from 0.
```
index:   0    1    2    3    4
value:  10   20   30   40   50
```
`arr[2]` is 30. Python also allows negative indexes: `arr[-1]` is the last element (50).

**Traversal:** visiting every element once, in order.
```python
for x in arr:             # by value
    print(x)

for i in range(len(arr)): # by index
    print(i, arr[i])
```

## Time complexity of array traversal
**O(n)** - each of the n elements is visited exactly once, with constant work per element.

## Why is array index access O(1)?
Because elements are stored contiguously and every element has the same size, the address
of any element is computed directly:

```
address(arr[i]) = base_address + i * element_size
```

That is one multiplication and one addition, regardless of the array size or the value of
`i`, so there is no searching or scanning: **O(1)**.

Example: base = 1000, element size = 4 bytes -> `arr[5]` is at 1000 + 5 x 4 = 1020.

(For comparison: a linked list has no such formula, so access by index is O(n).)

## Complexity summary
| Operation | Complexity | Reason |
|---|---|---|
| Access by index | O(1) | address formula |
| Traversal | O(n) | visit all n elements |
| Linear search | O(n) worst | may check every element |
| Insertion at beginning | O(n) | every element shifts right |
| Deletion at beginning | O(n) | every element shifts left |
| Insertion / deletion at end | O(1) | no shifting (amortized for append) |
