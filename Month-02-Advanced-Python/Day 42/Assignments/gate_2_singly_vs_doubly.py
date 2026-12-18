# GATE 2: Difference between singly and doubly linked lists, including memory
#
# | Feature              | Singly                      | Doubly                          |
# |----------------------|-----------------------------|---------------------------------|
# | Pointers per node    | 1 (next)                    | 2 (prev and next)               |
# | Traversal            | Forward only                | Forward and backward            |
# | Memory per node      | data + 1 pointer            | data + 2 pointers (more memory) |
# | Delete a known node  | Need the previous node: O(n)| O(1) using node.prev            |
# | Insert before a node | Need the previous node: O(n)| O(1)                            |
# | Implementation       | Simpler, fewer updates      | More pointer updates (4 on insert) |
import sys


class SNode:
    __slots__ = ("data", "next")          # __slots__ gives a compact, comparable size

    def __init__(self, data):
        self.data = data
        self.next = None


class DNode:
    __slots__ = ("data", "prev", "next")

    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


s, d = SNode(1), DNode(1)
print("Singly node :", sys.getsizeof(s), "bytes (data + 1 pointer)")
print("Doubly node :", sys.getsizeof(d), "bytes (data + 2 pointers)")
extra = sys.getsizeof(d) - sys.getsizeof(s)
print(f"Extra per node: {extra} bytes -> for 1,000,000 nodes about {extra * 1_000_000 / 1e6:.0f} MB more")
