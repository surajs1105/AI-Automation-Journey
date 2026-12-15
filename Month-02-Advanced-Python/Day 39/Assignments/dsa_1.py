# DSA 1: Circular singly linked list containing 10, 20, 30 and 40
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


nodes = [Node(v) for v in (10, 20, 30, 40)]
for i in range(len(nodes) - 1):
    nodes[i].next = nodes[i + 1]
nodes[-1].next = nodes[0]              # last node points back to the first

head = nodes[0]
print("head          :", head.data)
print("last node next:", nodes[-1].next.data, "(the head again, not None)")
print("Is circular   :", nodes[-1].next is head)
