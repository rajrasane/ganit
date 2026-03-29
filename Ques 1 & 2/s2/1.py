'''1]i)Write a Python program to find the extreme point from a list of 2-dimensional points. Use the min, max function with a lambda expression that selects the y-value of each point'''

points = [(1,2), (3,5), (4,1), (2,8), (6,3)]

# Minimum y-value point
min_point = min(points, key=lambda p: p[1])

# Maximum y-value point
max_point = max(points, key=lambda p: p[1])

print("Minimum point:", min_point)
print("Maximum point:", max_point)