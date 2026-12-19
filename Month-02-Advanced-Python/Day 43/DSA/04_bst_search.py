# Day 43 - GATE: BST search is O(log n) when balanced, O(n) when skewed
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def insert(root, value):
    if root is None:
        return Node(value)
    if value < root.data:
        root.left = insert(root.left, value)
    elif value > root.data:
        root.right = insert(root.right, value)
    return root


def search(root, target):
    steps = 0
    while root:
        steps += 1
        if target == root.data:
            return True, steps
        root = root.left if target < root.data else root.right
    return False, steps


def build(values):
    root = None
    for v in values:
        root = insert(root, v)
    return root


n = 127
# Balanced: insert the middle element first, recursively
def balanced_order(lo, hi):
    if lo > hi:
        return []
    mid = (lo + hi) // 2
    return [mid] + balanced_order(lo, mid - 1) + balanced_order(mid + 1, hi)


balanced = build(balanced_order(1, n))
skewed = build(range(1, n + 1))             # sorted insertion -> a chain

print(f"BST with {n} keys, searching for the deepest key ({n}):")
print("  balanced tree steps:", search(balanced, n)[1], "(about log2(n) + 1)")
print("  skewed tree steps  :", search(skewed, n)[1], "(= n, behaves like a linked list)")
