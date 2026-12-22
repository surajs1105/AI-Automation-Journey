# GATE 3: Worst-case search complexity of a BST = O(n)
# A BST only orders keys; it does not keep them balanced. If keys arrive in sorted (or reverse
# sorted) order every new node becomes the right (or left) child of the previous one, so the
# tree degenerates into a chain of height n-1 - effectively a linked list.  A search for the
# deepest key then compares with all n nodes: O(n).  Balanced trees have height ~log2(n): O(log n).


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


print(f"{'n':<8}{'skewed: comparisons':<22}{'balanced: comparisons'}")
for n in (7, 15, 100, 500):
    skewed = build(range(1, n + 1))
    mid_first = []

    def order(lo, hi):
        if lo > hi:
            return
        mid = (lo + hi) // 2
        mid_first.append(mid)
        order(lo, mid - 1)
        order(mid + 1, hi)

    order(1, n)
    balanced = build(mid_first)
    print(f"{n:<8}{search(skewed, n)[1]:<22}{search(balanced, n)[1]}")
