'''1]ii) Write the Python program for each of the following. 
a) Rotate the point (1, 1) about (1, 4) through angle π/2. 
b) Find distance between two points (0, 0) and (1, 0) 
c) Find the shearing of the point (3, 4) in X direction by 3 units. 
d)  Represent two dimensional points using point function (−2, 5). '''

from sympy import Matrix, cos, sin, pi, Point
import math

P = Matrix([1, 1, 1])
T1 = Matrix([[1, 0, -1],
             [0, 1, -4],
             [0, 0, 1]])

R = Matrix([[cos(pi/2), -sin(pi/2), 0],
            [sin(pi/2),  cos(pi/2), 0],
            [0, 0, 1]])

T2 = Matrix([[1, 0, 1],
             [0, 1, 4],
             [0, 0, 1]])

P_rot = T2 * R * T1 * P
print("a)", P_rot[:2])

d = math.dist((0, 0), (1, 0))
print("b)", d)

P2 = Matrix([3, 4])
T3 = Matrix([[1, 3],
             [0, 1]])
print("c)", T3 * P2)

p = Point(-2, 5)
print("d)", p)