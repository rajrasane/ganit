from collections import deque

def has_path_bfs(graph, src, dst):
    visited = set()
    queue = deque([src])

    while queue:
        node = queue.popleft()

        if node == dst:
            return True

        if node not in visited:
            visited.add(node)

            for neighbor in graph[node]:
                queue.append(neighbor)

    return False

# Example graph
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': [],
    'F': []
}

print(has_path_bfs(graph, 'A', 'F'))