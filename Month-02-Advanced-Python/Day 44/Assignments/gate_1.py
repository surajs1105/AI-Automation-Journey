# GATE 1: Maximum number of nodes in a binary tree of height 5 (root at height 0)
# Level k holds at most 2^k nodes, so max = 2^0 + 2^1 + ... + 2^5 = 2^(5+1) - 1 = 63
h = 5
levels = [2 ** k for k in range(h + 1)]
print(" + ".join(map(str, levels)), "=", sum(levels))
print(f"2^({h}+1) - 1 = {2 ** (h + 1)} - 1 = {2 ** (h + 1) - 1}")
