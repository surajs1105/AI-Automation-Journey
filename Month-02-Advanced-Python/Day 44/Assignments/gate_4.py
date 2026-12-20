# GATE 4: A binary tree has 12 nodes. How many edges?
# Every node except the root has exactly one parent edge, so edges = N - 1 = 11.
N = 12
print(f"Edges = N - 1 = {N} - 1 = {N - 1}")

# Check on a real tree built with 12 nodes
nodes = list(range(1, N + 1))
edges = [(nodes[(i - 1) // 2], nodes[i]) for i in range(1, N)]     # heap-style parent -> child
print("Edges listed:", edges)
print("Count       :", len(edges))
