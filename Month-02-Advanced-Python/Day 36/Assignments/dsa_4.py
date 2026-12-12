# DSA 4: Why does accessing an element by position in a linked list take O(n)?
#
# Array elements sit in contiguous memory, so address(arr[i]) = base + i * size: one
# calculation, O(1).  Linked-list nodes can be anywhere in memory; the only way to find
# the k-th node is to start at the head and follow `next` k times.  The worst case (last
# node) needs n-1 hops, so access by position is O(n).

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def build(n):
    head = None
    for v in range(n, 0, -1):
        node = Node(v * 10)
        node.next = head
        head = node
    return head


def get_at(head, position):
    hops, cur = 0, head
    while hops < position:
        cur = cur.next
        hops += 1
    return cur.data, hops


print(f"{'n':<8}{'position':<12}{'hops needed'}")
for n in (10, 100, 1000):
    for position in (0, n // 2, n - 1):
        _, hops = get_at(build(n), position)
        print(f"{n:<8}{position:<12}{hops}")
