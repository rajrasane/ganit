'''2]i) Write a python program to rotate the ray by 90o in clockwise direction having starting    
point (0, 0) and end point (4, 4). '''

from sympy import Matrix

start = Matrix([0, 0])
end = Matrix([4, 4])

T = Matrix([[0, 1],
            [-1, 0]])

start_new = T * start
end_new = T * end

print("Rotated Start:", start_new)
print("Rotated End:", end_new)