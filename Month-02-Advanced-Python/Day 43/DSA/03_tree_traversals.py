# Day 43 - GATE: preorder, inorder and postorder traversals of a BST
#          50
#        /    \
#      30      70
#     /  \    /  \
#    20  40  60  80
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def build():
    root = Node(50)
    root.left, root.right = Node(30), Node(70)
    root.left.left, root.left.right = Node(20), Node(40)
    root.right.left, root.right.right = Node(60), Node(80)
    return root


def preorder(n):                          # Root -> Left -> Right
    return [n.data] + preorder(n.left) + preorder(n.right) if n else []


def inorder(n):                           # Left -> Root -> Right
    return inorder(n.left) + [n.data] + inorder(n.right) if n else []


def postorder(n):                         # Left -> Right -> Root
    return postorder(n.left) + postorder(n.right) + [n.data] if n else []


root = build()
print("Preorder :", preorder(root))       # 50, 30, 20, 40, 70, 60, 80
print("Inorder  :", inorder(root))        # 20, 30, 40, 50, 60, 70, 80  (ascending for a BST)
print("Postorder:", postorder(root))      # 20, 40, 30, 60, 80, 70, 50
print("Inorder is sorted:", inorder(root) == sorted(inorder(root)))
