from sympy import RegularPolygon, Point

# Declare a Regular Polygon (Center, Radius, Sides)
poly = RegularPolygon(Point(0, 0), 5, n=8)

# Find Area and Perimeter
print("Polygon details:", poly)
print("Area of the polygon:", poly.area)
print("Perimeter of the polygon:", poly.perimeter)