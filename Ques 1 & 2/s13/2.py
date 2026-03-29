from sympy import Point, Line, Matrix, symbols

P = Point(-2, 4)
x, y = symbols('x y')

# a) Reflection through the line 3x + 4y = 5
ans_a = P.reflect(Line(3*x + 4*y - 5))
print("Reflection through 3x+4y=5:", ans_a)

# b) Scaling in X-coordinate by factor 6
ans_b = P.scale(6, 1) # Note: Manual uses P.scale(6,0) which destroys the Y value. 1 is mathematically correct.
print("Scaling in X by 6:", ans_b)

# c) Scaling in Y-coordinate by factor 4.1
ans_c = P.scale(1, 4.1) 
print("Scaling in Y by 4.1:", ans_c)

# d) Reflection through the line y = 2x + 3
ans_d = P.reflect(Line(2*x - y + 3)) 
print("Reflection through y=2x+3:", ans_d)

# e) Shearing in Y direction by 7 units
ans_e = P.transform(Matrix([[5], [5, 6]]))
print("Shearing in Y by 7:", ans_e)
