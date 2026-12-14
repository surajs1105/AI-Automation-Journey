# Day 38 - GATE practice: 100-node doubly linked list, reference to the 50th node
# Inserting a node immediately after it -> O(1): no traversal, just 4 pointer updates.
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


head = tail = None
nodes = []
for v in range(1, 101):
    n = Node(v)
    nodes.append(n)
    if head is None:
        head = tail = n
    else:
        tail.next, n.prev, tail = n, tail, n

node50 = nodes[49]                    # the reference we "already have"

new = Node(999)
new.prev = node50                     # 1
new.next = node50.next                # 2
if node50.next:
    node50.next.prev = new            # 3
node50.next = new                     # 4

count, cur = 0, head
while cur:
    count += 1
    cur = cur.next
print("Pointer updates needed: 4 (constant) -> O(1)")
print("Nodes now:", count, "| after 50 comes:", node50.next.data, "then", node50.next.next.data)
print("Backward check from the new node:", new.prev.data, "<-", new.data, "<-", new.next.prev.data)
