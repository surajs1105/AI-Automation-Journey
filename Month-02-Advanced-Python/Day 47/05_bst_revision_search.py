"""Day 47 learning program: BST insertion, inorder traversal and search."""
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def insert(root, value):
    if root is None:
        return Node(value)
    if value < root.value:
        root.left = insert(root.left, value)
    elif value > root.value:
        root.right = insert(root.right, value)
    return root

def search(root, key):
    if root is None:
        return False
    if root.value == key:
        return True
    if key < root.value:
        return search(root.left, key)
    return search(root.right, key)

def inorder(root):
    if root:
        inorder(root.left)
        print(root.value, end=" ")
        inorder(root.right)

root = None
for value in [50, 30, 70, 20, 40, 60, 80]:
    root = insert(root, value)

print("Inorder:", end=" ")
inorder(root)
print("\nSearch 60:", search(root, 60))
print("Search 90:", search(root, 90))
