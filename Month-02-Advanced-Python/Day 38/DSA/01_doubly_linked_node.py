# Day 38 - GATE: doubly linked list node (prev, data, next)
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


first = Node(10)
second = Node(20)
third = Node(30)

first.next = second
second.prev = first
second.next = third
third.prev = second

# Forward
cur = first
while cur:
    print(cur.data, end=" <-> " if cur.next else "\n")
    cur = cur.next

# Backward (impossible in a singly linked list)
cur = third
while cur:
    print(cur.data, end=" <-> " if cur.prev else "\n")
    cur = cur.prev

print("first.prev:", first.prev, "| third.next:", third.next)
