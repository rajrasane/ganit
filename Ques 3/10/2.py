# Function to count connected components using DFS
def count_components(graph):
    visited = set()
    count = 0

    for node in graph:
        if node not in visited:

            # Internal DFS function
            def internal_dfs(g, n, v):
                v.add(n)
                for neighbor in g[n]:
                    if neighbor not in v:
                        internal_dfs(g, neighbor, v)

            # Call DFS for current component
            internal_dfs(graph, node, visited)
            count += 1

    return count


# Example graph
g2 = {
    'A': ['B'],
    'B': ['A'],
    'C': ['D'],
    'D': ['C'],
    'E': []
}

# Output
print("Total Components:", count_components(g2))