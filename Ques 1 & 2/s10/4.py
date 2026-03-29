'''2]ii) Write a python program to create a regular polygon with center at (1,1), radius 3, and 6 
sides. Also find area and perimeter of polygon. '''

from sympy import *
from sympy.geometry import *

center = Point(1,1)
radius = 3

# Hexagon (6 sides)
poly = RegularPolygon(center, radius, 6)

print("Polygon:", poly)
print("Area:", poly.area)
print("Perimeter:", poly.perimeter)