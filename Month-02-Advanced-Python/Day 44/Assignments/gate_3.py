# GATE 3: Preorder, inorder and postorder of
#          25
#        /    \
#      15      35
#     /  \       \
#   10    20      40
from collections import deque


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def build(arr, i=0):
    """Build a tree from a heap-style list (children of i at 2i+1 and 2i+2; None = missing)."""
    if i >= len(arr) or arr[i] is None:
        return None
    node = Node(arr[i])
    node.left = build(arr, 2 * i + 1)
    node.right = build(arr, 2 * i + 2)
    return node


def draw(node, prefix="", is_left=None):
    if node is None:
        return
    draw(node.right, prefix + "      ", False)
    connector = "" if is_left is None else ("└── " if is_left else "┌── ")
    print(prefix + connector + str(node.data))
    draw(node.left, prefix + "      ", True)


def height(n):
    return -1 if n is None else 1 + max(height(n.left), height(n.right))


def count(n):
    return 0 if n is None else 1 + count(n.left) + count(n.right)


def preorder(n):
    return [n.data] + preorder(n.left) + preorder(n.right) if n else []


def inorder(n):
    return inorder(n.left) + [n.data] + inorder(n.right) if n else []


def postorder(n):
    return postorder(n.left) + postorder(n.right) + [n.data] if n else []


def is_full(n):          # every node has 0 or 2 children
    if n is None:
        return True
    if (n.left is None) != (n.right is None):
        return False
    return is_full(n.left) and is_full(n.right)


def is_perfect(n):       # count == 2^(h+1) - 1
    return n is not None and count(n) == 2 ** (height(n) + 1) - 1


def is_complete(n):      # level order: once a gap appears, no node may follow it
    if n is None:
        return True
    queue, gap = deque([n]), False
    while queue:
        cur = queue.popleft()
        for child in (cur.left, cur.right):
            if child is None:
                gap = True
            else:
                if gap:
                    return False
                queue.append(child)
    return True


def is_skewed(n):        # every internal node has exactly one child
    while n:
        if n.left and n.right:
            return False
        n = n.left or n.right
    return True


def describe(name, n):
    print(f"{name:<9} full={is_full(n)!s:<6} complete={is_complete(n)!s:<6} "
          f"perfect={is_perfect(n)!s:<6} skewed={is_skewed(n)!s:<6} nodes={count(n)} height={height(n)}")


root = Node(25)
root.left, root.right = Node(15), Node(35)
root.left.left, root.left.right = Node(10), Node(20)
root.right.right = Node(40)

draw(root)
print()
print("Preorder  (Root, Left, Right):", preorder(root))     # 25 15 10 20 35 40
print("Inorder   (Left, Root, Right):", inorder(root))      # 10 15 20 25 35 40
print("Postorder (Left, Right, Root):", postorder(root))    # 10 20 15 40 35 25
print("Inorder is sorted (it is a BST):", inorder(root) == sorted(inorder(root)))
