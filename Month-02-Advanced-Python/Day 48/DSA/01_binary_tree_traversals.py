class Node:
    def __init__(self, x):
        self.data, self.left, self.right = x, None, None
def preorder(n):
    if n: print(n.data, end=" "); preorder(n.left); preorder(n.right)
def inorder(n):
    if n: inorder(n.left); print(n.data, end=" "); inorder(n.right)
def postorder(n):
    if n: postorder(n.left); postorder(n.right); print(n.data, end=" ")
r=Node(50); r.left=Node(30); r.right=Node(70)
r.left.left=Node(20); r.left.right=Node(40)
r.right.left=Node(60); r.right.right=Node(80)
print("Preorder:", end=" "); preorder(r)
print("\nInorder:", end=" "); inorder(r)
print("\nPostorder:", end=" "); postorder(r)
