def max_at_level(level): return 2 ** level
def max_at_height(height): return 2 ** (height + 1) - 1
def edges(nodes): return nodes - 1 if nodes else 0
print("Max nodes at level 4:", max_at_level(4))
print("Max nodes at height 5:", max_at_height(5))
print("Edges for 75 nodes:", edges(75))
