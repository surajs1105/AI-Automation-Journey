class Node:
    def __init__(self,x): self.data,self.left,self.right=x,None,None
def count(n):
    return 0 if n is None else 1+count(n.left)+count(n.right)
def height_edges(n):
    return -1 if n is None else 1+max(height_edges(n.left),height_edges(n.right))
r=Node(1); r.left=Node(2); r.right=Node(3); r.left.left=Node(4); r.left.right=Node(5)
print("Nodes:",count(r)); print("Height (edges):",height_edges(r)); print("Edges:",count(r)-1)
