# Day 38 - Singly vs doubly: deleting a node when you already hold a reference to it
class SNode:
    def __init__(self, data):
        self.data = data
        self.next = None


class DNode:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


def build_singly(values):
    head = None
    for v in reversed(values):
        n = SNode(v); n.next = head; head = n
    return head


def build_doubly(values):
    head = tail = None
    for v in values:
        n = DNode(v)
        if head is None:
            head = tail = n
        else:
            tail.next, n.prev, tail = n, tail, n
    return head


def to_list(head):
    out = []
    while head:
        out.append(head.data); head = head.next
    return out


values = list(range(1, 11))

# SINGLY: to delete node X we must find the node BEFORE it -> traverse from the head: O(n)
head = build_singly(values)
target = head
for _ in range(7):
    target = target.next                       # the node holding 8
hops, prev = 0, head
while prev.next is not target:
    prev = prev.next
    hops += 1
prev.next = target.next
print("Singly: deleted 8 after", hops + 1, "hops ->", to_list(head))

# DOUBLY: target.prev gives the previous node directly -> O(1)
head = build_doubly(values)
target = head
for _ in range(7):
    target = target.next
target.prev.next = target.next
if target.next:
    target.next.prev = target.prev
print("Doubly: deleted 8 in 2 pointer updates ->", to_list(head))

print("\nPointers per node: singly = 1, doubly = 2 (more memory)")
