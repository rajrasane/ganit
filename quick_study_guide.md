# 🚨 Quick Study Guide (By Question) 🚨

---

# 📘 QUES 1 — Points, Geometry & Transformations

---

## [Q1] 2D Point Transformations using Sympy
> Slips: 1(ii), 2(ii), 3(ii), 4(ii), 8(ii), 10(ii), 11(ii), 12(ii), 13(ii)

```python
from sympy import *

P = Point(2, -5)  # Change to the slip's point

# Reflection through Y-axis
print(P.transform(Matrix([[-1,0,0],[0,1,0],[0,0,1]])))

# Scaling X by 3
print(P.scale(3, 1))

# Scaling Y by 2.5
print(P.scale(1, 2.5))

# Shearing X by k=4
print(P.transform(Matrix([[1,4,0],[0,1,0],[0,0,1]])))

# Shearing Y by k=3
print(P.transform(Matrix([[1,0,0],[3,1,0],[0,0,1]])))

# Rotation by 60° (pi/3)
print(P.rotate(pi/3))

# Reflection through y = -x
x, y = symbols('x y')
print(P.reflect(Line(x+y)))

# Reflection through y = x
print(P.reflect(Line(Point(0,0), Point(1,1))))
```

### 🧠 Quick Matrix Reference
| Transform | Matrix |
|-----------|--------|
| Reflect Y-axis | `[[-1,0,0],[0,1,0],[0,0,1]]` |
| Shear X by k | `[[1,k,0],[0,1,0],[0,0,1]]` |
| Shear Y by k | `[[1,0,0],[k,1,0],[0,0,1]]` |
| Shear X+Y by a,b | Apply X-shear, then Y-shear sequentially |

### Alt: Numpy style (Slip 12)
```python
import numpy as np
P = np.array([-2, 4])

R  = np.array([[-1,0],[0,1]])          # Reflect Y-axis
Sx = np.array([[6,0],[0,1]])           # Scale X by 6
Sy = np.array([[1,0],[0,4.1]])         # Scale Y by 4.1
Sh = np.array([[1,3.5],[0,1]])         # Shear X by 3.5

P1 = np.dot(R,  P)
P2 = np.dot(Sx, P1)
P3 = np.dot(Sy, P2)
P4 = np.dot(Sh, P3)
print("Final:", P4)
```

### Alt: Manual Point arithmetic (Slip 8 - special transforms)
```python
from sympy import *
P = Point(-2, 4)

# Reflection about y = x + 2 (shifting approach)
P1 = Point(P.y - 2, P.x + 2)

# Shearing X by 4
P2 = Point(P1.x + 4*P1.y, P1.y)

# Rotation by 60° (manual cos/sin)
theta = pi/3
P3 = Point(P2.x*cos(theta) - P2.y*sin(theta),
           P2.x*sin(theta) + P2.y*cos(theta))
```

---

## [Q1] Combined Line Transformations
> Slips: 5(ii), 6(ii), 7(ii), 14(ii)

```python
from sympy import *
A = Point(4, -1)
B = Point(3, 0)

# Shearing X (k=9)
M1 = Matrix([[1,9,0],[0,1,0],[0,0,1]])
A = A.transform(M1)
B = B.transform(M1)

# Rotation by pi
A = A.rotate(pi)
B = B.rotate(pi)

# Scaling X by 2
A = A.scale(2, 1)
B = B.scale(2, 1)

# Reflect through y = x
line = Line(Point(0,0), Point(1,1))
A = A.reflect(line)
B = B.reflect(line)

print("A:", A)
print("B:", B)
```

---

## [Q1] Lambda Sorting & Point Lists
> Slips: 2(i), 3(i), 4(i), 5(i), 6(i), 10(i), 11(i), 12(i)

```python
import math
points = [(3,4), (1,2), (5,1), (2,6)]

# Sort by X ascending / descending
print(sorted(points, key=lambda x: x[0]))
print(sorted(points, key=lambda x: x[0], reverse=True))

# Sort by Y
print(sorted(points, key=lambda p: p[1]))

# Sort by distance from origin
print(sorted(points, key=lambda p: math.dist(p,(0,0))))

# Extreme points
leftmost  = min(points, key=lambda p: p[0])
rightmost = max(points, key=lambda p: p[0])
topmost   = max(points, key=lambda p: p[1])
bottommost = min(points, key=lambda p: p[1])

# Count & clear
print("Count:", len(points))
points.clear()

# Add to list
points = []
points.append((1,2))
points.append((3,4))
```

---

## [Q1] Collinearity, Distance, Pairwise
> Slips: 1(i), 7(i), 13(i), 14(i)

```python
import math
from sympy import *

# Collinearity + Line distance (Slip 1)
A = Point(0,2); B = Point(5,2); C = Point(3,0)
print("Collinear?", Point.is_collinear(A,B,C))
line = Line(A,B)
print("Dist from C to line:", line.distance(C))

# Distance between 2 points (Slip 7)
d = math.dist((2,3), (7,8))
print("Distance:", d)

# Pairwise distances (Slip 13)
points = [(1,2),(4,6),(7,3)]
for i in range(len(points)-1):
    p1, p2 = points[i], points[i+1]
    print(f"Dist {p1} to {p2}:", math.dist(p1,p2))

# Collinearity, Ray, Length, Slope (Slip 14)
from sympy import Point, Ray, Line
P = Point(5,2); Q = Point(5,-2); R = Point(5,0)
print("Is collinear?", Point.is_collinear(P,Q,R))
ray_PQ = Ray(P, Q)
print("Ray:", ray_PQ)
print("Length P-Q:", P.distance(Q))
print("Slope:", Line(P,Q).slope)
```

---

## [Q1] Random & Collinear Points (Slip 8i)
```python
import random

# Three collinear points (on line y = x)
points = [(1,1), (2,2), (3,3)]

# Random extras
for i in range(5):
    x = random.randint(0,10)
    y = random.randint(0,10)
    points.append((x,y))

print("Points:", points)
```

---

## [Q1] Integer Point List (Slip 10i)
```python
nums = []
for i in range(3):
    n = int(input("Enter number: "))
    nums.append(n)

even_count = sum(1 for n in nums if n % 2 == 0)
print("List:", nums)
print("Even count:", even_count)
```

---

## [Q1] Rotate About Another Point (Slip 9ii)
```python
from sympy import Matrix, cos, sin, pi, Point
import math

# Rotate point (1,1) about (1,4) by pi/2
P = Matrix([1, 1, 1])
T1 = Matrix([[1,0,-1],[0,1,-4],[0,0,1]])     # Translate to pivot
R  = Matrix([[cos(pi/2),-sin(pi/2),0],[sin(pi/2),cos(pi/2),0],[0,0,1]])
T2 = Matrix([[1,0,1],[0,1,4],[0,0,1]])        # Translate back
P_rot = T2 * R * T1 * P
print(P_rot[:2])

# Shearing matrix style (Slip 11 alt)
from sympy import Matrix
P = Matrix([3, -1])
T1 = Matrix([[1, 0],[2, 1]])   # Shear Y by 2
print("a)", T1 * P)
T2 = Matrix([[0.5,0],[0,3]])   # Scale X=1/2, Y=3
print("b)", T2 * P)
```

---

## [Q1] Sympy RegularPolygon (Slip 14i)
```python
from sympy import RegularPolygon, Point
poly = RegularPolygon(Point(0,0), 5, n=8)
print("Area:", poly.area)
print("Perimeter:", poly.perimeter)
```

---

## [Q1] Pie Chart (Slip 9i)
```python
import matplotlib.pyplot as plt
labels = ['A', 'B', 'C', 'D', 'E']
sizes = [10, 20, 30, 25, 15]
plt.pie(sizes, labels=labels)
plt.title("Pie Chart")
plt.show()
```

---
---

# 📘 QUES 2 — Matplotlib, Sympy & Transformations

---

## [Q2] Matplotlib Shapes
> Slips: 1i, 3i, 5i, 8i, 11i

```python
import matplotlib.pyplot as plt

# Circle (Slip 1)
circle = plt.Circle((0, 0), 3, fill=False)
plt.gca().add_patch(circle)
plt.axis('equal')
plt.show()

# Ray / Arrow (Slip 11)
A = (0,0); B = (4,3)
plt.arrow(A[0], A[1], B[0], B[1], head_width=0.3, length_includes_head=True)
plt.plot(A[0], A[1], 'ro')
plt.xlim(-1,6); plt.ylim(-1,6)
plt.grid(); plt.show()
```

---

## [Q2] Numpy Matrix Transformation of Shapes
> Slips: 1ii, 8ii, 9i, 10i, 12ii, 13i

```python
import numpy as np
import matplotlib.pyplot as plt

# Scaling a square (Slips 1ii, 12ii)
sq  = np.array([[0,0],[2,0],[2,2],[0,2],[0,0]])
S   = np.array([[2,0],[0,3]])   # sx=2, sy=3
scaled = sq @ S
plt.plot(sq[:,0],sq[:,1], label="Original")
plt.plot(scaled[:,0],scaled[:,1], label="Scaled")
plt.gca().set_aspect('equal'); plt.legend(); plt.show()

# Translation (Slip 9i)
sq  = np.array([[0,1,1,0,0],[0,0,1,1,0]])
t   = np.array([[2],[1]])        # tx=2, ty=1
new = sq + t
plt.plot(sq[0],sq[1]); plt.plot(new[0],new[1]); plt.show()

# Rotation Matrix style (Slip 10i / 14ii)
from sympy import Matrix
start = Matrix([0,0]); end = Matrix([4,4])
T = Matrix([[0,1],[-1,0]])    # 90° clockwise
print("Rotated End:", T * end)
```

---

## [Q2] Sympy Polygons (Area, Perimeter, Angles, Convexity)
> Slips: 2i, 4ii, 5ii, 7i, 10ii

```python
from sympy import Point, Polygon
from sympy.geometry import RegularPolygon

# Regular Polygon (Slips 2i, 10ii)
poly = RegularPolygon(Point(1,1), radius=3, n=6)
print("Area:", poly.area)
print("Perimeter:", poly.perimeter)

# Polygon with 4 vertices (Slip 5ii)
p1,p2,p3,p4 = Point(0,0), Point(5,5), Point(0,10), Point(20,0)
poly2 = Polygon(p1,p2,p3,p4)
print("Area:", poly2.area)
print("Perimeter:", poly2.perimeter)

# Pentagon: Angles at each vertex (Slip 7i)
# Create polygon from specific points, access .angles

# Convexity check (Slip 4ii)
print("Is convex?", poly.is_convex())
```

---

## [Q2] Sympy Triangles (SSS/ASA/SAS, Types, Signed Area)
> Slips: 6i, 7ii, 11ii

```python
from sympy import Point, Triangle, Polygon

# Signed Area of triangle (Slip 11ii)
A = Point(1,0); B = Point(4,0); C = Point(3,3)
triangle = Polygon(A,B,C)
print("Signed Area:", triangle.area)

# Check Triangle type (Slip 7ii)
t = Triangle(A, B, C)
print("Is equilateral?", t.is_equilateral())
print("Is isosceles?",   t.is_isosceles())
print("Is right?",       t.is_right())
print("Is scalene?",     t.is_scalene())
```

---

## [Q2] Point on Left/Right of Line (Slip 9ii)
```python
from sympy import Point
A = Point(0,1); B = Point(3,1); P = Point(1,1)
value = (B.x - A.x)*(P.y - A.y) - (B.y - A.y)*(P.x - A.x)
if value > 0:    print("Left of line")
elif value < 0:  print("Right of line")
else:            print("ON the line")
```

---

## [Q2] Collinearity, Ray, Slope (Slip 14i)
```python
from sympy import Point, Ray, Line
P = Point(5,2); Q = Point(5,-2); R = Point(5,0)
print("Is collinear?", Point.is_collinear(P,Q,R))
print("Ray:", Ray(P,Q))
print("Length:", P.distance(Q))
print("Slope:", Line(P,Q).slope)
```

---

## [Q2] 3D Rotation with Sympy
> Slips: 12i, 13ii

```python
from sympy import *
P = Matrix([1, 0, 0])

# Rotation about Y-axis by 90° (clockwise through XZ-plane)
R = Matrix([[ cos(pi/2), 0, sin(pi/2)],
            [ 0,         1, 0        ],
            [-sin(pi/2), 0, cos(pi/2)]])
print("Rotated:", R * P)

# Rotation about Z-axis by 90°
R_z = Matrix([[cos(pi/2), -sin(pi/2), 0],
              [sin(pi/2),  cos(pi/2), 0],
              [0,           0,        1]])
print("Rotated (Z):", R_z * P)
```

---

## [Q2] 3D Surface Plot (Slip 2ii, 6ii)
```python
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-5,5,50); y = np.linspace(-5,5,50)
X,Y = np.meshgrid(x,y)

Z = np.sin(X**2 + Y**2)  # Slip 2
# Z = X**2 - Y**2         # Slip 6 (Saddle)

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.plot_surface(X, Y, Z)
ax.set_title("3D Surface")
plt.show()
```

---
---

# 📘 QUES 3 — Graph Algorithms & 3D Plotting

---

## [Q3] BFS Traversal (Slips 1, 3, 4, 7)

```python
from collections import deque

graph = {
    'A': ['B', 'C'], 'B': ['D', 'E'],
    'C': ['F'], 'D': [], 'E': [], 'F': []
}

# Basic BFS (Slip 3)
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

# Path exists check (Slip 4)
def has_path_bfs(graph, src, dst):
    visited = set()
    queue = deque([src])
    while queue:
        node = queue.popleft()
        if node == dst: return True
        if node not in visited:
            visited.add(node)
            for n in graph[node]:
                queue.append(n)
    return False

# All reachable nodes (Slip 7)
def reachable_nodes(graph, start):
    visited = {start}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for n in graph[node]:
            if n not in visited:
                visited.add(n)
                queue.append(n)
    return visited

bfs(graph, 'A')
```

---

## [Q3] DFS Traversal & Connected Components (Slips 8, 10, 14)

```python
# Recursive DFS (Slips 8, 14 — same code!)
def dfs_rec(graph, node, visited=None):
    if visited is None: visited = set()
    visited.add(node)
    print(node, end=" ")
    for n in graph[node]:
        if n not in visited:
            dfs_rec(graph, n, visited)

# Count connected components (Slip 10)
def count_components(graph):
    visited = set()
    count = 0
    for node in graph:
        if node not in visited:
            def internal_dfs(g, n, v):
                v.add(n)
                for neighbor in g[n]:
                    if neighbor not in v:
                        internal_dfs(g, neighbor, v)
            internal_dfs(graph, node, visited)
            count += 1
    return count
```

---

## [Q3] Cycle Detection (Slips 5, 6)

```python
from collections import deque

# BFS Cycle Detection — Kahn's algo (Slip 5)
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
    return count != len(graph)  # True = has cycle

# DFS Cycle Detection (Slip 6)
def is_cyclic_directed(graph):
    visited = set(); rec_stack = set()
    def dfs(node):
        visited.add(node); rec_stack.add(node)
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

---

## [Q3] Dijkstra's Algorithm (Slip 2)

```python
import heapq

graph = {'A': [('B',1),('C',3)], 'B': [('D',2)], 'C': [('D',1)], 'D': []}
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
path = []; current = end
while current != start:
    path.append(current)
    current = parent[current]
path.append(start)
print(path[::-1])
```

---

## [Q3] Bellman-Ford (Slips 6, 11)

```python
vertices = ['A', 'B', 'C']
edges = [('A','B',4), ('A','C',5), ('B','C',-6)]

dist = {v: float('inf') for v in vertices}
dist['A'] = 0

for _ in range(len(vertices) - 1):
    for u, v, w in edges:
        if dist[u] + w < dist[v]:
            dist[v] = dist[u] + w

print("Shortest distances:", dist)

# Slip 6 variant: print "unreachable" if inf
for v in vertices:
    if dist[v] == float('inf'): print(f"{v} is unreachable")
    else: print(f"Distance to {v}:", dist[v])
```

---

## [Q3] TSP Nearest Neighbour (Slip 5)

```python
dist = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]
visited = [0]; cost = 0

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

## [Q3] Euler Circuit Check (Slip 13)

```python
def euler_circuit(degrees):
    return all(d % 2 == 0 for d in degrees)

degrees = [3, 3, 3, 5]
print("Euler Circuit exists:", euler_circuit(degrees))
```

---

## [Q3] Polygon Angles & Convexity (Slip 9)

```python
from sympy import Point, Polygon
a,b,c,d = Point(1,1), Point(4,1), Point(5,3), Point(2,4)
poly = Polygon(a, b, c, d)

print("Angle at A:", poly.angles[a])
print("Angle at B:", poly.angles[b])
print("Angle at C:", poly.angles[c])
print("Angle at D:", poly.angles[d])
print("Is convex?", poly.is_convex())
```

---

## [Q3] 3D Surfaces, Wireframes & Shapes

### Surface Plot (Slips 2, 11, 13)
```python
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-6,6,50); y = np.linspace(-6,6,50)
X,Y = np.meshgrid(x, y)

Z = X**2 + Y**2                              # Slip 2: Parabola
# Z = np.sin(X**2+Y**2)/(X**2+Y**2+1e-6)   # Slip 11: Ripple
# Z = np.sin(X) + np.cos(Y)                 # Slip 13: sin+cos

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.plot_surface(X, Y, Z, cmap='viridis')
ax.set_title("Surface Plot")
plt.show()
```

### Wireframe (Slips 7, 9, 14)
```python
# Same setup as above, change the plot call:
ax.plot_wireframe(X, Y, Z, color='red')  # Slip 7: red wireframe

# Circular wireframe (Slip 14)
theta = np.linspace(0, 2*np.pi, 100)
r = np.linspace(0, 5, 50)
R, Theta = np.meshgrid(r, theta)
X = R*np.cos(Theta); Y = R*np.sin(Theta); Z = np.sin(R)
ax.plot_wireframe(X, Y, Z)
```

### Cylinder (Slip 4)
```python
r=3; h=5
theta = np.linspace(0, 2*np.pi, 50)
z = np.linspace(0, h, 50)
theta, z = np.meshgrid(theta, z)
X = r*np.cos(theta); Y = r*np.sin(theta); Z = z
ax.plot_surface(X, Y, Z); ax.set_title("3D Cylinder")
plt.show()
```

### Sphere (Slip 10)
```python
theta = np.linspace(0, 2*np.pi, 50)
phi   = np.linspace(0, np.pi, 50)
theta, phi = np.meshgrid(theta, phi)
r = 5
X = r*np.sin(phi)*np.cos(theta)
Y = r*np.sin(phi)*np.sin(theta)
Z = r*np.cos(phi)
ax.plot_surface(X, Y, Z); ax.set_title("3D Sphere")
plt.show()
```

### 3D Rotation + Plot Points (Slip 8)
```python
import numpy as np
import matplotlib.pyplot as plt

R = np.array([[0,-1,0],[1,0,0],[0,0,1]])
point = np.array([1,0,0])
rotated_point = np.dot(R, point)
print("Rotated Point:", rotated_point)

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
points = [(0,0,0),(1,0,0),(1,1,1)]
for p in points: ax.scatter(*p)
ax.set_title("3D Cube Points")
plt.show()
```

---

## 🎯 Exam Quick Reference

| Q | What to expect | Key trick |
|---|---|---|
| Q1(i) | Lambda sorting, collinearity, list ops | `sorted(pts, key=lambda p: p[0])` |
| Q1(ii) | 2D point transforms | `P.transform(Matrix(...))` / `np.dot()` |
| Q2(i) | Matplotlib shape / Sympy polygon / 3D rotation | `plt.gca().add_patch()` / `poly.area` |
| Q2(ii) | Numpy transform shape / Sympy triangle / 3D surface | `sq@S` / `ax.plot_surface()` |
| Q3(i) | BFS, DFS, Dijkstra, Bellman-Ford, TSP, Euler | Use `deque` for BFS; `visited=None` for recursive DFS |
| Q3(ii) | 3D surface/wireframe/sphere/cylinder | Same meshgrid setup, change Z formula |
