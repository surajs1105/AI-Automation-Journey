# Day 46 - GATE: inorder successor vs inorder predecessor for deleting a two-child node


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


values = [50, 30, 70, 20, 40, 60, 80]
root = build(values)
inorder_list = inorder(root)
i = inorder_list.index(50)
print("Inorder      :", inorder_list)
print("Predecessor of 50:", inorder_list[i - 1], "(largest in the LEFT subtree)")
print("Successor   of 50:", inorder_list[i + 1], "(smallest in the RIGHT subtree)")
print("find_max(left) =", find_max(root.left).value, "| find_min(right) =", find_min(root.right).value)

print("\nDelete the root 50 with the SUCCESSOR method:")
a = delete(build(values), 50)
draw(a)
print("inorder:", inorder(a))

print("\nDelete the root 50 with the PREDECESSOR method:")
b = delete_predecessor(build(values), 50)
draw(b)
print("inorder:", inorder(b))
print("\nBoth results are valid BSTs with the same inorder sequence.")
