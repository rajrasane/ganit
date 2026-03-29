# Distance matrix
dist = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

visited = [0]  # start from city 0
cost = 0

while len(visited) < 4:
    last = visited[-1]

    # Find nearest unvisited city
    next_city = min(
        [i for i in range(4) if i not in visited],
        key=lambda x: dist[last][x]
    )

    cost += dist[last][next_city]
    visited.append(next_city)

# Return to starting city
cost += dist[visited[-1]][visited[0]]

print("Path:", visited + [visited[0]])
print("Cost:", cost)