'''Apply following transformation on point P having position vector [2,-5]
a) Reflection through Y−axis
b) Scaling in X-coordinate by factor 3
c) Shearing in Y-Direction by 3 units
d) Reflection through the line y = − x'''

from sympy import *

P = Point(2,-5)

# a) Reflection through Y-axis
print(P.transform(Matrix([[-1,0,0],[0,1,0],[0,0,1]])))

# b) Scaling in X-coordinate by factor 3
print(P.scale(3,1))

# c) Shearing in Y-direction by 3 units
print(P.transform(Matrix([[1,0,0],[3,1,0],[0,0,1]])))

# d) Reflection through the line y = -x
x,y = symbols('x y')
print(P.reflect(Line(x+y)))