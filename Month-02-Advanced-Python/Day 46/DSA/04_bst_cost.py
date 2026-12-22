# Day 46 - GATE: BST operation cost, counted in comparisons (balanced vs skewed)


class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def insert(root, value):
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
            break
    return root


def build(values):
    root = None
    for v in values:
        root = insert(root, v)
    return root


def search(root, key):
    if root is None:
        return False
    if root.value == key:
        return True
    if key < root.value:
        return search(root.left, key)
    return search(root.right, key)


def search_path(root, key):
    path = []
    while root:
        path.append(root.value)
        if key == root.value:
            return True, path
        root = root.left if key < root.value else root.right
    return False, path


def find_min(root):
    while root.left:
        root = root.left
    return root


def find_max(root):
    while root.right:
        root = root.right
    return root


def delete(root, key):
    """Delete using the inorder SUCCESSOR (smallest value in the right subtree)."""
    if root is None:
        return None
    if key < root.value:
        root.left = delete(root.left, key)
    elif key > root.value:
        root.right = delete(root.right, key)
    else:
        # Case 1 and Case 2
        if root.left is None:
            return root.right
        if root.right is None:
            return root.left
        # Case 3
        successor = find_min(root.right)
        root.value = successor.value
        root.right = delete(root.right, successor.value)
    return root


def delete_predecessor(root, key):
    """Same, but using the inorder PREDECESSOR (largest value in the left subtree)."""
    if root is None:
        return None
    if key < root.value:
        root.left = delete_predecessor(root.left, key)
    elif key > root.value:
        root.right = delete_predecessor(root.right, key)
    else:
        if root.left is None:
            return root.right
        if root.right is None:
            return root.left
        predecessor = find_max(root.left)
        root.value = predecessor.value
        root.left = delete_predecessor(root.left, predecessor.value)
    return root


def inorder(n):
    return inorder(n.left) + [n.value] + inorder(n.right) if n else []


def preorder(n):
    return [n.value] + preorder(n.left) + preorder(n.right) if n else []


def draw(node, prefix="", is_left=None):
    if node is None:
        return
    draw(node.right, prefix + "      ", False)
    connector = "" if is_left is None else ("└── " if is_left else "┌── ")
    print(prefix + connector + str(node.value))
    draw(node.left, prefix + "      ", True)


def mid_first(lo, hi, out):
    if lo > hi:
        return out
    mid = (lo + hi) // 2
    out.append(mid)
    mid_first(lo, mid - 1, out)
    mid_first(mid + 1, hi, out)
    return out


print(f"{'n':<8}{'balanced height':<17}{'skewed height':<15}{'search max: balanced / skewed'}")
for n in (15, 127, 500):
    balanced = build(mid_first(1, n, []))
    skewed = build(range(1, n + 1))
    hb = len(search_path(balanced, n)[1])
    hs = len(search_path(skewed, n)[1])
    print(f"{n:<8}{hb - 1:<17}{hs - 1:<15}{hb} / {hs}")
print("\nSearch, insertion and deletion all follow ONE root-to-node path: O(height).")
print("Balanced: height ~ log2(n) -> O(log n)  |  Skewed: height = n-1 -> O(n)")
