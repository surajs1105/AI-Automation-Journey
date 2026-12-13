# Day 37 - GATE: linked list insertion and deletion (beginning and end)
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_beginning(self, data):         # O(1)
        new_node = Node(data)
        new_node.next = self.head             # 1. link new node to old head
        self.head = new_node                  # 2. move head

    def insert_end(self, data):               # O(n) without a tail pointer
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def delete_beginning(self):               # O(1)
        if self.head is None:
            return
        self.head = self.head.next

    def delete_end(self):                     # O(n): need the second-last node
        if self.head is None:
            return
        if self.head.next is None:            # only one node
            self.head = None
            return
        current = self.head
        while current.next.next:
            current = current.next
        current.next = None

    def display(self):
        parts, current = [], self.head
        while current:
            parts.append(str(current.data))
            current = current.next
        print(" -> ".join(parts + ["None"]))


ll = LinkedList()
for v in (10, 20, 30):
    ll.insert_end(v)
ll.display()

ll.insert_beginning(5)
print("Insert 5 at beginning :", end=" "); ll.display()

ll.insert_end(40)
print("Insert 40 at end      :", end=" "); ll.display()

ll.delete_beginning()
print("Delete at beginning   :", end=" "); ll.display()

ll.delete_end()
print("Delete at end         :", end=" "); ll.display()
