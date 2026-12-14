# DSA 3: Backward traversal of a doubly linked list (start at the tail, follow prev)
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
        current, parts = self.head, []
        while current:
            parts.append(str(current.data))
            current = current.next
        print("Forward : " + " -> ".join(parts))

    def traverse_backward(self):
        current, parts = self.tail, []
        while current:
            parts.append(str(current.data))
            current = current.prev
        print("Backward: " + " -> ".join(parts))


dll = DoublyLinkedList()
for v in (10, 20, 30):
    dll.append(v)
dll.traverse_forward()
dll.traverse_backward()
