# Circular Queue full and empty conditions

For the one-reserved-slot implementation:

- Empty: `front == -1`
- Full: `(rear + 1) % N == front`
- Next index: `(index + 1) % N`

`N` is the array size. Since one slot is reserved, maximum stored elements = `N - 1`.
