# Day 43 - GATE: tree terminology on the lesson's tree
#          A
#         / \
#        B   C
#       / \   \
#      D   E   F
tree = {"A": ["B", "C"], "B": ["D", "E"], "C": ["F"], "D": [], "E": [], "F": []}
root = "A"

parent = {child: p for p, kids in tree.items() for child in kids}


def depth(node):                         # edges from the root down to the node
    return 0 if node == root else 1 + depth(parent[node])


def height(node):                        # edges on the longest downward path to a leaf
    return 0 if not tree[node] else 1 + max(height(c) for c in tree[node])


print("Root          :", root)
print("Children of A :", tree["A"])
print("Parent of D   :", parent["D"])
print("Siblings of B :", [c for c in tree[parent["B"]] if c != "B"])
print("Leaf nodes    :", [n for n, kids in tree.items() if not kids])
print("Degree of A   :", len(tree["A"]))
print("Depth of A    :", depth("A"), "| depth of D:", depth("D"))
print("Height of tree:", height(root), "edges")
print("Number of edges:", sum(len(k) for k in tree.values()), "(always nodes - 1 =", len(tree) - 1, ")")
