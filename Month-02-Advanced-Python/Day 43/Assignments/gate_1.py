# GATE 1: A binary tree with seven nodes - root, leaves, parent-child relationships, height
#            1
#          /   \
#         2     3
#        / \   / \
#       4   5 6   7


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


root = Node(1)
root.left, root.right = Node(2), Node(3)
root.left.left, root.left.right = Node(4), Node(5)
root.right.left, root.right.right = Node(6), Node(7)

draw(root)
print()


def leaves(n):
    if n is None:
        return []
    if n.left is None and n.right is None:
        return [n.data]
    return leaves(n.left) + leaves(n.right)


def relations(n):
    if n is None:
        return
    kids = [c.data for c in (n.left, n.right) if c]
    if kids:
        print(f"  parent {n.data} -> children {kids}")
    relations(n.left)
    relations(n.right)


print("Root          :", root.data)
print("Leaf nodes    :", leaves(root))
print("Parent-child  :")
relations(root)
print("Siblings      : (2, 3), (4, 5), (6, 7)")
print("Height        :", height(root), "edges (levels 0, 1, 2)")
print("Nodes / edges :", 7, "/", 6)
