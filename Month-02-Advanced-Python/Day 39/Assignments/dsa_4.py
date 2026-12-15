# DSA 4: Why does traversing a circular linked list take O(n) time?
#
# A traversal visits each of the n nodes exactly once and does constant work per node
# (print/read the data, then move to .next). It stops when the pointer returns to the
# starting node, so the total number of steps is n  ->  O(n).
# The circle does not make it faster or slower: there is still no shortcut to any node.

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def build_circular(n):
    head = Node(1)
    tail = head
    for v in range(2, n + 1):
        tail.next = Node(v)
        tail = tail.next
    tail.next = head
    return head


def traverse_count(head):
    steps, current = 0, head
    while True:
        steps += 1
        current = current.next
        if current is head:
            break
    return steps


print(f"{'n':<8}{'steps':<8}")
for n in (1, 10, 100, 1000, 10000):
    print(f"{n:<8}{traverse_count(build_circular(n)):<8}")
