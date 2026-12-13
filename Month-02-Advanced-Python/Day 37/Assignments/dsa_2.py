# DSA 2: Function to insert a new node at the beginning  (O(1))
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def insert_beginning(head, data):
    new_node = Node(data)
    new_node.next = head          # step 1: connect to the old first node
    return new_node               # step 2: the new node is the new head


def display(head):
    parts = []
    while head:
        parts.append(str(head.data))
        head = head.next
    print(" -> ".join(parts + ["None"]))


head = None
for v in (40, 30, 20, 10):
    head = insert_beginning(head, v)      # works on an empty list too
display(head)

head = insert_beginning(head, 5)
display(head)
