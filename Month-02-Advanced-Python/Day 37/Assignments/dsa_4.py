# DSA 4: Why does searching in a singly linked list take O(n)?
#
# A singly linked list has no index and no ordering to exploit. Each node only knows the
# NEXT node, so the search must start at the head and visit nodes one by one until it finds
# the target.  In the worst case (target is last, or absent) every one of the n nodes is
# visited, so the time grows linearly with n: O(n).
# Even if the list is sorted, we cannot jump to the middle, so binary search does not help.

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


def search(head, target):
    visited, current = 0, head
    while current:
        visited += 1
        if current.data == target:
            return True, visited
        current = current.next
    return False, visited


print(f"{'n':<8}{'target first':<15}{'target last':<14}{'target absent'}")
for n in (10, 100, 1000):
    h = build(n)
    print(f"{n:<8}{search(h, 1)[1]:<15}{search(h, n)[1]:<14}{search(h, -1)[1]}")
