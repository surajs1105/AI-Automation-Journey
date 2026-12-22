# Day 45 - GATE: BST insertion and searching
# Insert 50, 30, 70, 20, 40, 60, 80  (smaller -> left, greater -> right)


class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def insert(root, value):
    """Iterative insert (a skewed tree of 500+ nodes would exceed Python's recursion limit)."""
    node = Node(value)
    if root is None:
        return node
    current = root
    while True:
        if value < current.value:
            if current.left is None:
                current.left = node
                break
            current = current.left
        elif value > current.value:
            if current.right is None:
                current.right = node
                break
            current = current.right
        else:
            break                      # duplicate keys are ignored
    return root


def build(values):
    root = None
    for v in values:
        root = insert(root, v)
    return root


def search(root, target):
    steps = 0
    while root:
        steps += 1
        if target == root.value:
            return True, steps
        root = root.left if target < root.value else root.right
    return False, steps


def height(n):
    return -1 if n is None else 1 + max(height(n.left), height(n.right))


def inorder(n):
    return inorder(n.left) + [n.value] + inorder(n.right) if n else []


def preorder(n):
    return [n.value] + preorder(n.left) + preorder(n.right) if n else []


def postorder(n):
    return postorder(n.left) + postorder(n.right) + [n.value] if n else []


def draw(node, prefix="", is_left=None):
    if node is None:
        return
    draw(node.right, prefix + "      ", False)
    connector = "" if is_left is None else ("└── " if is_left else "┌── ")
    print(prefix + connector + str(node.value))
    draw(node.left, prefix + "      ", True)


root = None
for value in [50, 30, 70, 20, 40, 60, 80]:
    root = insert(root, value)
    print(f"inserted {value:<3} -> inorder: {inorder(root)}")

print("\nFinal BST:")
draw(root)

# Search for 60: 50 -> right -> 70 -> left -> 60
found, steps = search(root, 60)
print(f"\nsearch(60): found={found} in {steps} comparisons (50 -> 70 -> 60)")
print("search(65):", search(root, 65))
