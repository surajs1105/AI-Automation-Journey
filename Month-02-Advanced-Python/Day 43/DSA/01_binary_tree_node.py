# Day 43 - GATE: binary tree node (data, left, right)
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


root = Node(50)
root.left = Node(30)
root.right = Node(70)
root.left.left = Node(20)
root.left.right = Node(40)

print(root.data)
print(root.left.data)
print(root.right.data)
print("Leaf nodes have no children:", root.left.left.left, root.left.left.right)
