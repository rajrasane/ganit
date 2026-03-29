'''2]i) Write a Python program to draw a ray starting from point A and extending in one    
direction. '''

import matplotlib.pyplot as plt

# Starting point
A = (0, 0)

# Direction point
B = (4, 3)

# Draw ray using arrow
plt.arrow(A[0], A[1], B[0], B[1],
          head_width=0.3, length_includes_head=True)

# Mark starting point
plt.plot(A[0], A[1], 'ro')

plt.title("Ray from A in direction of B")
plt.xlim(-1, 6)
plt.ylim(-1, 6)

plt.grid()
plt.show()
