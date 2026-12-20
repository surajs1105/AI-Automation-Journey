# Day 44 - GATE example: maximum nodes in a binary tree of height 4 (edges, root at height 0)
h = 4
levels = [2 ** k for k in range(h + 1)]
print(" + ".join(map(str, levels)), "=", sum(levels))
print(f"2^({h}+1) - 1 = {2 ** (h + 1)} - 1 = {2 ** (h + 1) - 1}")

# Exam trap: height can be counted in EDGES (root = 0) or in LEVELS (root = 1).
#   edges: max nodes = 2^(h+1) - 1   -> h = 4 gives 31
#   levels: max nodes = 2^L - 1      -> a tree with 5 LEVELS gives 31 as well
# The two formulas describe the same tree; always read how the question defines "height"
# before choosing a formula (height 4 in edges = 5 levels).
