from sympy import Point, Polygon

# Define vertices
a = Point(1, 1)
b = Point(4, 1)
c = Point(5, 3)
d = Point(2, 4)

# Create polygon
poly = Polygon(a, b, c, d)

# Find angles at each vertex
print("Angles at vertices:")
print("Angle at A:", poly.angles[a])
print("Angle at B:", poly.angles[b])
print("Angle at C:", poly.angles[c])
print("Angle at D:", poly.angles[d])

# Check convexity
print("\nIs polygon convex?", poly.is_convex())