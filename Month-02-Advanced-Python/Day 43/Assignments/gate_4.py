# GATE 4: Maximum number of nodes in a binary tree of height h (root at height 0)
#
# Level k (k = 0..h) holds at most 2^k nodes, so
#   max nodes = 2^0 + 2^1 + ... + 2^h = 2^(h+1) - 1
#
# Height 3:  1 + 2 + 4 + 8 = 15  =  2^4 - 1
# (Quiz Q8, height 2: 1 + 2 + 4 = 7 = 2^3 - 1)

for h in range(0, 6):
    levels = [2 ** k for k in range(h + 1)]
    print(f"height {h}: {' + '.join(map(str, levels)):<22} = {sum(levels):<3} (2^{h + 1} - 1 = {2 ** (h + 1) - 1})")

print("\nAnswer for height 3:", 2 ** 4 - 1)
