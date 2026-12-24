class Node:
    def __init__(self, x): self.key, self.left, self.right = x, None, None
def insert(r, x):
    if r is None: return Node(x)
    if x < r.key: r.left = insert(r.left, x)
    elif x > r.key: r.right = insert(r.right, x)
    return r
def search(r, x):
    if r is None or r.key == x: return r
    return search(r.left, x) if x < r.key else search(r.right, x)
def inorder(r):
    if r: inorder(r.left); print(r.key, end=" "); inorder(r.right)
root=None
for x in [50,30,70,20,40,60,80]: root=insert(root,x)
print("BST inorder:", end=" "); inorder(root)
print("\nSearch 60:", "Found" if search(root,60) else "Not found")
