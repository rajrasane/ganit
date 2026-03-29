# Define vertices and edges (u, v, weight)
vertices = ['A', 'B', 'C']
edges = [
    ('A', 'B', 4),
    ('A', 'C', 5),
    ('B', 'C', -6)
]

# Initialize distances
dist = {v: float('inf') for v in vertices}
dist['A'] = 0   # Source vertex

# Relax edges |V| - 1 times
for _ in range(len(vertices) - 1):
    for u, v, w in edges:
        if dist[u] + w < dist[v]:
            dist[v] = dist[u] + w

# Print shortest distances
print("Shortest distances from source A:")
print(dist)