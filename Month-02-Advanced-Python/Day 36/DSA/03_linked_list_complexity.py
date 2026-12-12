# Day 36 - Linked list operation costs, measured by counting node visits
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def build(n):
    head = None
    for v in range(n, 0, -1):
        node = Node(v)
        node.next = head
        head = node
    return head


def access(head, position):             # hops needed
    hops, cur = 0, head
    while hops < position:
        cur = cur.next
        hops += 1
    return hops


def search(head, target):               # nodes visited
    visited, cur = 0, head
    while cur:
        visited += 1
        if cur.data == target:
            break
        cur = cur.next
    return visited


print(f"{'n':<8}{'access last':<14}{'search last':<14}{'insert at head':<16}{'insert after node'}")
for n in (10, 100, 1000):
    head = build(n)
    print(f"{n:<8}{access(head, n - 1):<14}{search(head, n):<14}{'2 steps':<16}{'2 steps'}")
print("\nAccess/search: O(n) | insert at beginning: O(1) | insert after a known node: O(1)")
