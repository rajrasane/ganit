'''1]i) Write a Python program to Create Point List. Count all the points in the list and then   
Also remove all points from the list in python. '''

# Create list of points
points = [(1,2), (3,4), (5,6)]

# Count points
print("Number of points:", len(points))

# Remove all points
points.clear()

print("List after removing points:", points)