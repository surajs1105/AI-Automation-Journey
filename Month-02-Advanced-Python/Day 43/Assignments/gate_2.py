# GATE 2: Preorder, inorder and postorder of
#          40
#        /    \
#      20      60
#     /  \    /  \
#   10   30  50   70


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def draw(node, prefix="", is_left=None):
    """Print the tree sideways: right subtree on top, root at the left."""
    if node is None:
        return
    draw(node.right, prefix + "      ", False)
    connector = "" if is_left is None else ("└── " if is_left else "┌── ")
    print(prefix + connector + str(node.data))
    draw(node.left, prefix + "      ", True)


def height(node):
    return -1 if node is None else 1 + max(height(node.left), height(node.right))


def preorder(n):
    return [n.data] + preorder(n.left) + preorder(n.right) if n else []


def inorder(n):
    return inorder(n.left) + [n.data] + inorder(n.right) if n else []


def postorder(n):
    return postorder(n.left) + postorder(n.right) + [n.data] if n else []


root = Node(40)
root.left, root.right = Node(20), Node(60)
root.left.left, root.left.right = Node(10), Node(30)
root.right.left, root.right.right = Node(50), Node(70)

draw(root)
print()
print("Preorder  (Root, Left, Right):", preorder(root))     # 40 20 10 30 60 50 70
print("Inorder   (Left, Root, Right):", inorder(root))      # 10 20 30 40 50 60 70
print("Postorder (Left, Right, Root):", postorder(root))    # 10 30 20 50 70 60 40
print("Inorder of a BST is sorted  :", inorder(root) == sorted(inorder(root)))
