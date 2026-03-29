import heapq

graph = {
    'A': [('B', 1), ('C', 3)],
    'B': [('D', 2)],
    'C': [('D', 1)],
    'D': []
}

start, end = 'A', 'D'

# Initialize distances and parent map
dist = {v: float('inf') for v in graph}
parent = {}

dist[start] = 0
pq = [(0, start)]

# Dijkstra's Algorithm
while pq:
    d, u = heapq.heappop(pq)

    for v, w in graph[u]:
        if d + w < dist[v]:
            dist[v] = d + w
            parent[v] = u
            heapq.heappush(pq, (dist[v], v))

# Reconstruct path
path = []
current = end

while current != start:
    path.append(current)
    current = parent[current]

path.append(start)

# Print shortest path
print(path[::-1])