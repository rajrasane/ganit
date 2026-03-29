'''1]i) Write a Python program to store a list of 2D points and then sort them in ascending and   
    descending order of their x-coordinate. '''

points = [(3,4), (1,2), (5,1), (2,6)]

# Ascending order (based on x)
print(sorted(points, key=lambda x: x[0]))

# Descending order (based on x)
print(sorted(points, key=lambda x: x[0], reverse=True))