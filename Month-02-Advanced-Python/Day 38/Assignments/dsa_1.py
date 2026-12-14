# DSA 1: Doubly linked list containing 10, 20 and 30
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


dll = DoublyLinkedList()
for v in (10, 20, 30):
    dll.append(v)

print("head:", dll.head.data, "| tail:", dll.tail.data)
print("head.next:", dll.head.next.data, "| tail.prev:", dll.tail.prev.data)
print("head.prev:", dll.head.prev, "| tail.next:", dll.tail.next)
