# DSA 3: Function to delete the last node  (O(n))
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def build(values):
    head = None
    for v in reversed(values):
        node = Node(v)
        node.next = head
        head = node
    return head


def delete_last(head):
    if head is None:                  # empty list
        return None
    if head.next is None:             # single node: list becomes empty
        return None
    current = head
    while current.next.next:          # stop at the SECOND-last node
        current = current.next
    current.next = None
    return head


def display(head):
    parts = []
    while head:
        parts.append(str(head.data))
        head = head.next
    print(" -> ".join(parts + ["None"]))


head = build([10, 20, 30, 40])
display(head)
head = delete_last(head); display(head)
head = delete_last(head); display(head)
head = delete_last(head); display(head)
head = delete_last(head); display(head)     # single node -> empty
head = delete_last(head); display(head)     # empty list: safe
