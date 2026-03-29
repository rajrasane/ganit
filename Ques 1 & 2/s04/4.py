'''2]ii) Using sympy, create a polygon with the given vertices and check 
whether the polygon is convex ? Vertices: (0,0) , (1,0) ,(5,1), (0,1).'''

from sympy import *

p = Polygon((0,0),(1,0),(5,1),(0,1))

print(p.is_convex())