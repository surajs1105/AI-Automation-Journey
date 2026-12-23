"""Day 47 learning program: BST deletion using the inorder successor."""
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

def find_min(root):
    while root.left is not None:
        root = root.left
    return root

def delete(root, key):
    if root is None:
        return None

    if key < root.value:
        root.left = delete(root.left, key)
    elif key > root.value:
        root.right = delete(root.right, key)
    else:
        if root.left is None:
            return root.right
        if root.right is None:
            return root.left

        successor = find_min(root.right)
        root.value = successor.value
        root.right = delete(root.right, successor.value)

    return root

def inorder(root):
    if root:
        inorder(root.left)
        print(root.value, end=" ")
        inorder(root.right)

root = None
for value in [50, 30, 70, 20, 40, 60, 80]:
    root = insert(root, value)

print("Before deleting 30:", end=" ")
inorder(root)
root = delete(root, 30)
print("\nAfter deleting 30:", end=" ")
inorder(root)
print()
