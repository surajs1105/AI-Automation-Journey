# DSA 2: Singly linked list containing 10, 20 and 30
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


first = Node(10)
second = Node(20)
third = Node(30)

first.next = second
second.next = third           # third.next stays None: it is the last node
head = first                  # the head is the entry point to the list

print("head.data                 =", head.data)
print("head.next.data            =", head.next.data)
print("head.next.next.data       =", head.next.next.data)
print("head.next.next.next       =", head.next.next.next)
