# Vertices and edges
vertices = ['A', 'B', 'C', 'D']
edges = [('A', 'B', 1)]

# Initialize distances
dist = {v: float('inf') for v in vertices}
dist['A'] = 0

# Relax edges |V|-1 times
for _ in range(len(vertices) - 1):
    for u, v, w in edges:
        if dist[u] != float('inf'):
            dist[v] = min(dist[v], dist[u] + w)

# Print distances
for v in vertices:
    if dist[v] == float('inf'):
        print(f"{v} is unreachable")
    else:
        print(f"Distance to {v}:", dist[v])