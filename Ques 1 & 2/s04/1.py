'''1]i) Write a Python program to sort a list of 2-dimensional points based on their distance from         
the origin (0,0). Use the math.dist()  function inside the sorted ( ) key to compute the 
distance of each point.'''

import math

points = [(3,4), (1,1), (0,2), (5,5)]

# Sort based on distance from origin
sorted_points = sorted(points, key=lambda p: math.dist(p,(0,0)))

print(sorted_points)