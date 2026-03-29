from collections import deque

def is_cyclic_bfs(graph):
    # Compute in-degree of each node
    indegree = {v: 0 for v in graph}
    
    for u in graph:
        for v in graph[u]:
            indegree[v] += 1

    # Queue for nodes with 0 in-degree
    queue = deque([v for v in graph if indegree[v] == 0])
    
    count = 0

    while queue:
        node = queue.popleft()
        count += 1

        for neighbor in graph[node]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)

    # If count != number of nodes → cycle exists
    return count != len(graph)


# Example directed graph
graph = {
    'A': ['B'],
    'B': ['C'],
    'C': ['A']  # cycle here
}

print(is_cyclic_bfs(graph))