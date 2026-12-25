class Node:
    def __init__(self, x): self.key, self.left, self.right = x, None, None
def insert(r, x):
    if r is None: return Node(x)
    if x < r.key: r.left = insert(r.left, x)
    elif x > r.key: r.right = insert(r.right, x)
    return r
def minimum(n):
    while n.left: n = n.left
    return n
def delete(r, x):
    if r is None: return None
    if x < r.key: r.left = delete(r.left, x)
    elif x > r.key: r.right = delete(r.right, x)
    else:
        if r.left is None: return r.right
        if r.right is None: return r.left
        s = minimum(r.right); r.key = s.key; r.right = delete(r.right, s.key)
    return r
def inorder(r):
    if r: inorder(r.left); print(r.key, end=" "); inorder(r.right)
root = None
for x in [45, 25, 65, 15, 35, 55, 75]: root = insert(root, x)
root = delete(root, 45)
print("After deleting 45:", end=" "); inorder(root)
