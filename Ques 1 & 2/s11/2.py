'''1]ii) Apply each of the following transformations on the point P [3,−1]. 
a) Shearing in Y direction by 2 units. 
       b) Scaling in X and Y direction by 1/2 and 3 units respectively. 
c) Shearing in both X and Y direction by -2 and 4 units.'''

from sympy import Matrix

P = Matrix([3, -1])

T1 = Matrix([[1, 0],
             [2, 1]])
print("a)", T1 * P)

T2 = Matrix([[1/2, 0],
             [0, 3]])
print("b)", T2 * P)

T3 = Matrix([[1, -2],
             [4, 1]])
print("c)", T3 * P)