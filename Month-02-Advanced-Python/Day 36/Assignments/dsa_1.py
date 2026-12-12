# DSA 1: Node class with data and next
class Node:
    def __init__(self, data):
        self.data = data          # the value stored in the node
        self.next = None          # reference to the next node (None = end of list)


node = Node(10)
print("data:", node.data)
print("next:", node.next)
