# Day 44 - GATE: properties of binary trees (root at level/height 0)
print("Property 1 - maximum nodes at level L = 2^L")
print(f"{'Level':<8}{'Max nodes'}")
for level in range(5):
    print(f"{level:<8}{2 ** level}")

print("\nProperty 2 - maximum nodes in a tree of height h = 2^(h+1) - 1")
for h in range(5):
    print(f"h = {h}: {2 ** (h + 1) - 1}")

print("\nProperty 3 - minimum nodes in a tree of height h = h + 1 (a single chain)")
for h in range(5):
    print(f"h = {h}: {h + 1}")

print("\nEdges = N - 1:  N = 10 -> E =", 10 - 1)
