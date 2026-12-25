class Node:
    def __init__(self, x): self.x, self.left, self.right = x, None, None
def add(r, x):
    if r is None: return Node(x)
    if x < r.x: r.left = add(r.left, x)
    elif x > r.x: r.right = add(r.right, x)
    return r
def pre(r):
    if r: print(r.x, end=" "); pre(r.left); pre(r.right)
def ino(r):
    if r: ino(r.left); print(r.x, end=" "); ino(r.right)
def post(r):
    if r: post(r.left); post(r.right); print(r.x, end=" ")
root = None
for x in [45, 25, 65, 15, 35, 55, 75]: root = add(root, x)
print("Preorder:", end=" "); pre(root)
print("\nInorder:", end=" "); ino(root)
print("\nPostorder:", end=" "); post(root)
