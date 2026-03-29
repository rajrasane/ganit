'''1]i)  Write a Python program to generate a set of points not in general position in   
2D space.  
a) Include at least three collinear points. 
b) Add some random points that may or may not be collinear. 
c) Store the points as tuples in a list and print the list. '''

import random

# Three collinear points (on line y = x)
points = [(1,1), (2,2), (3,3)]

# Add some random points
for i in range(5):
    x = random.randint(0,10)
    y = random.randint(0,10)
    points.append((x,y))

# Print points
print("Points:", points)