'''2]ii) Write a Python program using sympy to find the area and perimeter of a polygon whose    
vertices are (0,0), (5,5), (0,10), (20,0).  '''

from sympy import *

p = Polygon((0,0), (5,5), (0,10), (20,0))

print("Area =", p.area)
print("Perimeter =", p.perimeter)