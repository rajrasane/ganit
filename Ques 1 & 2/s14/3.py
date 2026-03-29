from sympy import Point, Ray, Line

P = Point(5, 2)
Q = Point(5, -2)
R = Point(5, 0)

# 1. Check if points are collinear
is_collin = Point.is_collinear(P, Q, R)
print("Are the points collinear?", is_collin)

# 2. Declare the ray passing through P and Q
ray_PQ = Ray(P, Q)
print("Ray:", ray_PQ)

# 3. Find the length (distance) between P and Q
length = P.distance(Q)
print("Length between P and Q:", length)

# 4. Find the slope of the ray (using Line class to access slope property)
slope = Line(P, Q).slope
print("Slope of the ray:", slope) 