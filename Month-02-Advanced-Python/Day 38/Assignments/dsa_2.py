# DSA 2: Forward traversal of a doubly linked list
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, data):
        node = Node(data)
        if self.head is None:
            self.head = self.tail = node
            return
        node.prev = self.tail
        self.tail.next = node
        self.tail = node

    def traverse_forward(self):
        current = self.head
        parts = []
        while current:
            parts.append(str(current.data))
            current = current.next
        print("None <-> " + " <-> ".join(parts) + " <-> None" if parts else "Empty list")


dll = DoublyLinkedList()
for v in (10, 20, 30):
    dll.append(v)
dll.traverse_forward()
DoublyLinkedList().traverse_forward()
