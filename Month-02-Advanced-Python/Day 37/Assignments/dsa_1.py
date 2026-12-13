# DSA 1: Singly linked list containing 10, 20, 30, 40
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


head = None
for value in reversed([10, 20, 30, 40]):          # build from the back
    node = Node(value)
    node.next = head
    head = node

current, parts = head, []
while current:
    parts.append(str(current.data))
    current = current.next
print(" -> ".join(parts + ["None"]))
