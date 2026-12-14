# DSA 4: Two advantages of a doubly linked list over a singly linked list
#
# 1. BACKWARD TRAVERSAL: each node has a prev pointer, so the list can be walked from the
#    tail to the head (and moving "back one step" is O(1)). A singly linked list can only go forward.
#
# 2. EASIER / FASTER DELETION (and insertion before) given a node reference: node.prev gives the
#    previous node directly, so a known node can be removed in O(1). In a singly linked list you must
#    traverse from the head to find the previous node: O(n).
#
# (Trade-off: each node stores 2 pointers instead of 1, so it uses more memory and each
#  insert/delete updates more pointers.)

class SNode:
    def __init__(self, data):
        self.data = data
        self.next = None


class DNode:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


n = 1000
# singly list of n nodes
head = None
for v in range(n, 0, -1):
    node = SNode(v); node.next = head; head = node
# doubly list of n nodes
dhead = dtail = None
for v in range(1, n + 1):
    node = DNode(v)
    if dhead is None:
        dhead = dtail = node
    else:
        dtail.next, node.prev, dtail = node, dtail, node

# Delete the LAST node, given only a reference to it
last_s = head
while last_s.next:
    last_s = last_s.next
steps_singly = 0
prev = head
while prev.next is not last_s:           # must search for the previous node
    prev = prev.next
    steps_singly += 1
prev.next = None

dtail.prev.next = None                   # doubly: previous node is one pointer away

print(f"Delete last node of {n} (reference known):")
print(f"  singly: {steps_singly + 1} hops to find the previous node -> O(n)")
print("  doubly: 1 step (tail.prev) -> O(1)")
