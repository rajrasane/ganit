'''1]ii)Apply following transformations on point P[4, −2]'''

from sympy import *

P = Point(4,-2)

# a) Reflection through Y-axis
print(P.transform(Matrix([[-1,0,0],[0,1,0],[0,0,1]])))

# b) Scaling in X-coordinate by factor 3
print(P.scale(3,1))

# c) Scaling in Y-coordinate by factor 2.5
print(P.scale(1,2.5))

# d) Reflection through line y = -x
x,y = symbols('x y')
print(P.reflect(Line(x+y)))