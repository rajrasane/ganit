'''1]ii)  Write a python program to find the combined transformation of the line segment between    
      the points A[3, 2] & B[2,−3] for the following sequence of transformations:-'''

from sympy import *
A = Point(3,2)
B = Point(2,-3)
print("A =", A)
print("B =", B)

# a) Reflection through Y-axis
M1 = Matrix([[-1,0,0],[0,1,0],[0,0,1]])
A = A.transform(M1)
B = B.transform(M1)
print("After reflection through Y-axis:")
print("A =", A)
print("B =", B)

# b) Scaling in X-coordinate by factor 3
A = A.scale(3,1)
B = B.scale(3,1)
print("After scaling in X-coordinate by factor 3:")
print("A =", A)
print("B =", B)

# c) Shearing in Y-Direction by 3 units
M2 = Matrix([[1,0,0],[3,1,0],[0,0,1]])
A = A.transform(M2)
B = B.transform(M2)
print("After shearing in Y-Direction by 3 units:")
print("A =", A)
print("B =", B)


# d) Reflection through the line y = − x
x,y = symbols('x y')
line = Line(x+y)
A = A.reflect(line)
B = B.reflect(line)
print("After reflection through the line y = -x:")
print("A =", A)
print("B =", B)

