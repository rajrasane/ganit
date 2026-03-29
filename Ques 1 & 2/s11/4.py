'''2]ii) Represent a triangle with vertices (1,0), (4,0), (3,3).Find signed area of the triangle.'''

from sympy import Point, Polygon

A = Point(1, 0)
B = Point(4, 0)
C = Point(3, 3)

triangle = Polygon(A, B, C)

print("Signed Area:", triangle.area)