'''2]ii) Check whether point P(1,1) lies RIGHT-ON or left-ON of the line AB  
where A(0,1), B(3,1).  '''

from sympy import Point

A = Point(0, 1)
B = Point(3, 1)
P = Point(1, 1)

value = (B.x - A.x)*(P.y - A.y) - (B.y - A.y)*(P.x - A.x)

if value > 0:
    print("Left of line AB")
elif value < 0:
    print("Right of line AB")
else:
    print("Point lies ON the line AB")