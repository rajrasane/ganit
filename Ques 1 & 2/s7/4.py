'''2]ii) Write a Python program using sympy to construct different triangles and check whether    
they are isosceles, right-angled, and scalene. '''

from sympy import *
from sympy.geometry import *

# Define triangle
A = Point(0, 0)
B = Point(4, 0)
C = Point(2, 3)

t = Triangle(A, B, C)

# Check properties
print("Is Isosceles:", t.is_isosceles())
print("Is Right Angled:", t.is_right())
print("Is Scalene:", t.is_scalene())