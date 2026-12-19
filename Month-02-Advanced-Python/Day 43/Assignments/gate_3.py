# GATE 3: Insert 40, 20, 60, 10, 30, 50, 70 into a BST and draw the final tree
# Rule: smaller values go left, greater values go right.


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


def insert(root, value):
    if root is None:
        return Node(value)
    if value < root.data:
        root.left = insert(root.left, value)
    elif value > root.data:
        root.right = insert(root.right, value)
    return root


root = None
for v in (40, 20, 60, 10, 30, 50, 70):
    root = insert(root, v)
    print(f"inserted {v:<3} -> inorder: {inorder(root)}")

print("\nFinal BST:")
draw(root)
print("\nHeight:", height(root), "| Preorder:", preorder(root))
print("The tree is perfectly balanced because the first key (40) is the median.")
