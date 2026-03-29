# 🚨 Quick Study Guide — Based on YOUR Code 🚨

Memorize **6 patterns**, not 40+ questions. Every snippet below is from YOUR actual files.

---

## ⭐ Pattern 1: Point Transformations using Sympy (Most Common!)

> **Covers:** Q1 Slips 1-8, 10-13 | Q2 Slips 9, 10, 12, 13

```python
from sympy import *

P = Point(2, -5)

# Reflection through Y-axis
print(P.transform(Matrix([[-1,0,0],[0,1,0],[0,0,1]])))

# Scaling X by 3
print(P.scale(3, 1))

# Shearing Y by 3
print(P.transform(Matrix([[1,0,0],[3,1,0],[0,0,1]])))

# Reflection through y = -x
x, y = symbols('x y')
print(P.reflect(Line(x+y)))

# Rotation by 60°
print(P.rotate(pi/3))
```

### 🧠 Quick Matrix Cheat Sheet:
| Transform | 3×3 Matrix |
|-----------|-----------|
| Reflect Y-axis | `[[-1,0,0],[0,1,0],[0,0,1]]` |
| Shear X by k | `[[1,k,0],[0,1,0],[0,0,1]]` |
| Shear Y by k | `[[1,0,0],[k,1,0],[0,0,1]]` |

### Combined Line Transform (Q1 Slips 5-7, 14):
```python
from sympy import *
A = Point(4,-1)
B = Point(3,0)

# Shearing X (k=9)
M1 = Matrix([[1,9,0],[0,1,0],[0,0,1]])
A = A.transform(M1)
B = B.transform(M1)

# Rotation by pi
A = A.rotate(pi)
B = B.rotate(pi)

# Scaling X by 2
A = A.scale(2,1)
B = B.scale(2,1)

# Reflection through y = x
line = Line(Point(0,0), Point(1,1))
A = A.reflect(line)
B = B.reflect(line)

print(A)
print(B)
```

### Alt: Numpy style (Q1 Slip 12):
```python
import numpy as np

P = np.array([-2, 4])

# Reflection Y-axis
R = np.array([[-1,0],[0,1]])
P1 = np.dot(R, P)

# Scaling X by 6
Sx = np.array([[6,0],[0,1]])
P2 = np.dot(Sx, P1)

# Shearing X by k
Sh = np.array([[1,3.5],[0,1]])
P3 = np.dot(Sh, P2)
```

---

## ⭐ Pattern 2: Lists & Lambda Sorting

> **Covers:** Q1 Slips 2-6, 10-12

```python
points = [(3,4), (1,2), (5,1), (2,6)]

# Sort by X ascending / descending
print(sorted(points, key=lambda x: x[0]))
print(sorted(points, key=lambda x: x[0], reverse=True))

# Extreme point by Y
min_point = min(points, key=lambda p: p[1])
max_point = max(points, key=lambda p: p[1])

# Sort by distance from origin
import math
sorted_points = sorted(points, key=lambda p: math.dist(p,(0,0)))

# Extreme points (all 4)
leftmost  = min(points, key=lambda p: p[0])
rightmost = max(points, key=lambda p: p[0])
topmost   = max(points, key=lambda p: p[1])
bottommost = min(points, key=lambda p: p[1])
```

### Point list operations (Q1 Slips 11, 12):
```python
points = [(1,2), (3,4), (5,6)]
print("Count:", len(points))
points.clear()  # Remove all
```

---

## ⭐ Pattern 3: Sympy Geometry (Polygons, Triangles, Collinearity)

> **Covers:** Q1 Slips 1, 14 | Q2 Slips 2, 4-7, 10, 11 | Q3 Slip 9

### Collinearity + Line distance (Q1 Slip 1):
```python
from sympy import *
A = Point(0,2)
B = Point(5,2)
C = Point(3,0)

print(Point.is_collinear(A,B,C))

line = Line(A,B)
print(line.distance(C))
```

### Regular Polygon (Q1 Slip 14, Q2 Slips 2, 10):
```python
from sympy import *
from sympy.geometry import *

poly = RegularPolygon(Point(0,0), 5, n=8)
print("Area:", poly.area)
print("Perimeter:", poly.perimeter)
```

### Polygon with vertices + angles + convex check (Q3 Slip 9):
```python
from sympy import Point, Polygon
a = Point(1, 1)
b = Point(4, 1)
c = Point(5, 3)
d = Point(2, 4)

poly = Polygon(a, b, c, d)
print("Angle at A:", poly.angles[a])
print("Is convex?", poly.is_convex())
```

### Triangle signed area (Q2 Slip 11):
```python
from sympy import Point, Polygon
A = Point(1, 0)
B = Point(4, 0)
C = Point(3, 3)
triangle = Polygon(A, B, C)
print("Signed Area:", triangle.area)
```

### Point left/right of line (Q2 Slip 9):
```python
from sympy import Point
A = Point(0, 1)
B = Point(3, 1)
P = Point(1, 1)
value = (B.x - A.x)*(P.y - A.y) - (B.y - A.y)*(P.x - A.x)
if value > 0: print("Left")
elif value < 0: print("Right")
else: print("ON the line")
```

---

## ⭐ Pattern 4: Matplotlib 2D Shapes

> **Covers:** Q2 Slips 1, 3, 5, 8, 11

### Circle (Q2 Slip 1):
```python
import matplotlib.pyplot as plt
circle = plt.Circle((0, 0), 3, fill=False)
plt.gca().add_patch(circle)
plt.axis('equal')
plt.show()
```

### Square + Scaling/Translation using numpy (Q2 Slips 1, 9, 12):
```python
import numpy as np
import matplotlib.pyplot as plt

# Scaling
sq = np.array([[0,0],[2,0],[2,2],[0,2],[0,0]])
S = np.array([[2,0],[0,3]])
scaled = sq@S
plt.plot(sq[:,0],sq[:,1])
plt.plot(scaled[:,0],scaled[:,1])
plt.gca().set_aspect('equal')
plt.show()
```

```python
# Translation
sq = np.array([[0,1,1,0,0],[0,0,1,1,0]])
t = np.array([[2],[1]])
new = sq+t
plt.plot(sq[0],sq[1])
plt.plot(new[0],new[1])
plt.show()
```

### Pie chart (Q1 Slip 9):
```python
import matplotlib.pyplot as plt
labels = ['A', 'B', 'C', 'D', 'E']
sizes = [10, 20, 30, 25, 15]
plt.pie(sizes, labels=labels)
plt.title("Pie Chart")
plt.show()
```

### Ray (Q2 Slip 11):
```python
import matplotlib.pyplot as plt
A = (0, 0)
B = (4, 3)
plt.arrow(A[0], A[1], B[0], B[1], head_width=0.3, length_includes_head=True)
plt.plot(A[0], A[1], 'ro')
plt.xlim(-1, 6); plt.ylim(-1, 6)
plt.grid()
plt.show()
```

---

## ⭐ Pattern 5: 3D Surface / Wireframe / Shapes

> **Covers:** Q2 Slips 2, 6 | Q3 Slips 2, 4, 7, 9, 10, 11, 13, 14

### Surface Plot Template (Q3 Slip 2):
```python
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-6, 6, 50)
y = np.linspace(-6, 6, 50)
X, Y = np.meshgrid(x, y)
Z = X**2 + Y**2  # Change formula per question

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.plot_surface(X, Y, Z)
ax.set_title("Surface Plot")
plt.show()
```

### Wireframe Plot (Q3 Slip 7):
```python
# Same setup as above, just change the plot call:
ax.plot_wireframe(X, Y, Z, color='red')
```

### Cylinder (Q3 Slip 4):
```python
import numpy as np
import matplotlib.pyplot as plt

r = 3; h = 5
theta = np.linspace(0, 2*np.pi, 50)
z = np.linspace(0, h, 50)
theta, z = np.meshgrid(theta, z)
X = r * np.cos(theta)
Y = r * np.sin(theta)
Z = z

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.plot_surface(X, Y, Z)
ax.set_title("3D Cylinder")
plt.show()
```

### Sphere (Q3 Slip 10):
```python
import numpy as np
import matplotlib.pyplot as plt

theta = np.linspace(0, 2*np.pi, 50)
phi = np.linspace(0, np.pi, 50)
theta, phi = np.meshgrid(theta, phi)
r = 5
X = r * np.sin(phi) * np.cos(theta)
Y = r * np.sin(phi) * np.sin(theta)
Z = r * np.cos(phi)

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.plot_surface(X, Y, Z)
ax.set_title("3D Sphere")
plt.show()
```

### 3D Rotation (Q2 Slip 12, Q3 Slip 12):
```python
from sympy import *
P = Matrix([1, 0, 0])

# Rotation about Y-axis by 90°
R = Matrix([[cos(pi/2), 0, sin(pi/2)],
            [0, 1, 0],
            [-sin(pi/2), 0, cos(pi/2)]])
P_new = R * P
print("Rotated Point:", P_new)
```

---

## ⭐ Pattern 6: Graph Algorithms (BFS & DFS)

> **Covers:** Q3 Slips 1, 3, 4, 5, 6, 7, 8, 10, 14

### BFS Template (Q3 Slip 3):
```python
from collections import deque

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [], 'E': [], 'F': []
}

def bfs(graph, start):
    visited = {start}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        print(node, end=" ")
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

bfs(graph, 'A')
```

### DFS Recursive (Q3 Slip 8):
```python
def dfs_rec(graph, node, visited=None):
    if visited is None:
        visited = set()
    visited.add(node)
    print(node, end=" ")
    for n in graph[node]:
        if n not in visited:
            dfs_rec(graph, n, visited)

dfs_rec(graph, 'A')
```

### Dijkstra's (Q3 Slip 2):
```python
import heapq

graph = {'A': [('B', 1), ('C', 3)], 'B': [('D', 2)], 'C': [('D', 1)], 'D': []}
start, end = 'A', 'D'

dist = {v: float('inf') for v in graph}
parent = {}
dist[start] = 0
pq = [(0, start)]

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
print(path[::-1])
```

### Bellman-Ford (Q3 Slips 6, 11):
```python
vertices = ['A', 'B', 'C']
edges = [('A', 'B', 4), ('A', 'C', 5), ('B', 'C', -6)]

dist = {v: float('inf') for v in vertices}
dist['A'] = 0

for _ in range(len(vertices) - 1):
    for u, v, w in edges:
        if dist[u] + w < dist[v]:
            dist[v] = dist[u] + w

print(dist)
```

### BFS Cycle Detection (Q3 Slip 5):
```python
from collections import deque

def is_cyclic_bfs(graph):
    indegree = {v: 0 for v in graph}
    for u in graph:
        for v in graph[u]:
            indegree[v] += 1
    queue = deque([v for v in graph if indegree[v] == 0])
    count = 0
    while queue:
        node = queue.popleft()
        count += 1
        for neighbor in graph[node]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)
    return count != len(graph)
```

### DFS Cycle Detection (Q3 Slip 6):
```python
def is_cyclic_directed(graph):
    visited = set()
    rec_stack = set()
    def dfs(node):
        visited.add(node)
        rec_stack.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                if dfs(neighbor): return True
            elif neighbor in rec_stack:
                return True
        rec_stack.remove(node)
        return False
    for node in graph:
        if node not in visited:
            if dfs(node): return True
    return False
```

### Euler Circuit Check (Q3 Slip 13):
```python
def euler_circuit(degrees):
    return all(d % 2 == 0 for d in degrees)

degrees = [3, 3, 3, 5]
print("Euler Circuit exists:", euler_circuit(degrees))
```

### TSP Greedy (Q3 Slip 5):
```python
dist = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]
visited = [0]
cost = 0
while len(visited) < 4:
    last = visited[-1]
    next_city = min([i for i in range(4) if i not in visited],
                    key=lambda x: dist[last][x])
    cost += dist[last][next_city]
    visited.append(next_city)
cost += dist[visited[-1]][visited[0]]
print("Path:", visited + [visited[0]])
print("Cost:", cost)
```

---

## 🎯 Exam Strategy

1. **Identify which of the 6 patterns** your slip belongs to
2. **Write the template** from memory, then plug in specific values
3. **Easiest free marks**: Lambda sorting (Pattern 2), Circle/Pie chart (Pattern 4), BFS/DFS (Pattern 6)
4. **Most common**: Point transformations (Pattern 1) — appears in ~15 slips across Q1 & Q2
5. **3D plots** (Pattern 5) are always the same setup — only the Z formula changes
