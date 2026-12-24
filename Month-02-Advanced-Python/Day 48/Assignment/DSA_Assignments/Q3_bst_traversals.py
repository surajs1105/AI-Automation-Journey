class Node:
    def __init__(self,x): self.x,self.left,self.right=x,None,None
def add(r,x):
    if r is None: return Node(x)
    if x<r.x: r.left=add(r.left,x)
    elif x>r.x: r.right=add(r.right,x)
    return r
def pre(r):
    if r: print(r.x,end=" "); pre(r.left); pre(r.right)
def ino(r):
    if r: ino(r.left); print(r.x,end=" "); ino(r.right)
def post(r):
    if r: post(r.left); post(r.right); print(r.x,end=" ")
r=None
for x in [40,20,60,10,30,50,70]: r=add(r,x)
print("Preorder:",end=" "); pre(r)
print("\nInorder:",end=" "); ino(r)
print("\nPostorder:",end=" "); post(r)
# Expected: 40 20 10 30 60 50 70 | 10 20 30 40 50 60 70 | 10 30 20 50 70 60 40
