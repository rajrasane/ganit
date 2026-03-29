# Recursive DFS function
def dfs_rec(graph, node, visited=None):
    if visited is None:
        visited = set()

    # Mark current node as visited
    visited.add(node)
    print(node, end=" ")

    # Visit all unvisited neighbors
    for n in graph[node]:
        if n not in visited:
            dfs_rec(graph, n, visited)


# Example graph (adjacency list)
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': [],
    'F': []
}

# Call DFS starting from node 'A'
dfs_rec(graph, 'A')