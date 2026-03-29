def shortest_path(graph, start, end):
    queue = [(start, [start])]

    while queue:
        (vertex, path) = queue.pop(0)

        for next_node in set(graph[vertex]) - set(path):
            if next_node == end:
                return path + [next_node]
            else:
                queue.append((next_node, path + [next_node]))

# Example usage
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

print(shortest_path(graph, 'A', 'F'))