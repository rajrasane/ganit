'''1]i) Write a Python program a point from a list of 2-dimensional points.. Use the min    
    and max function with a lambda expression as the key. 
a)   to find leftmost point . b)  to find rightmost point. c) to find topmost point  
d) to find  bottommost point. '''

# List of 2D points
points = [(4, 2), (1, 5), (3, 1), (2, 7)]

# a) Leftmost point (minimum x)
leftmost = min(points, key=lambda p: p[0])
print("Leftmost point:", leftmost)

# b) Rightmost point (maximum x)
rightmost = max(points, key=lambda p: p[0])
print("Rightmost point:", rightmost)

# c) Topmost point (maximum y)
topmost = max(points, key=lambda p: p[1])
print("Topmost point:", topmost)

# d) Bottommost point (minimum y)
bottommost = min(points, key=lambda p: p[1])
print("Bottommost point:", bottommost)