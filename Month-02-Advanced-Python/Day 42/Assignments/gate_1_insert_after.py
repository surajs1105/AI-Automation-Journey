# GATE 1: Singly linked list 10 -> 20 -> 30 -> 40, then insert 15 after 10
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def display(head):
    parts = []
    while head:
        parts.append(str(head.data))
        head = head.next
    print(" -> ".join(parts + ["None"]))


head = None
for v in reversed([10, 20, 30, 40]):
    node = Node(v)
    node.next = head
    head = node
display(head)

# Insert 15 after the node holding 10 (we already hold a reference to it: it is the head)
new_node = Node(15)
new_node.next = head.next       # 1st: connect the new node to the rest of the list
head.next = new_node            # 2nd: connect the previous node to the new node
display(head)                   # 10 -> 15 -> 20 -> 30 -> 40 -> None

# Order matters: reversing the two statements would lose 20, 30 and 40.
# With the reference known, insertion is O(1); finding "the node holding 10" in general is O(n).
