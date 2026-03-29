'''2]i) Write a Python program to draw an X–Y axis manually using plotting. Also display a point in specific coordinate '''

import matplotlib.pyplot as plt

# Draw axes
plt.axhline(0, color='black')
plt.axvline(0, color='black')

# Plot a point
x, y = 3, 4
plt.plot(x, y, 'ro')

plt.text(x, y, "(3,4)")

plt.xlim(-5,5)
plt.ylim(-5,5)

plt.title("X-Y Axis with Point")
plt.show()