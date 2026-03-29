'''1]i) Write a Python program to sort a list of 2-dimensional points in ascending and descending    
order of their  x- co- ordinate. Use the sorted () function with a lambda function as the    
key  and set  reverse = True.'''

points = [(4,2), (1,5), (3,1), (2,6)]

# Ascending
print(sorted(points, key=lambda x: x[0]))

# Descending
print(sorted(points, key=lambda x: x[0], reverse=True))