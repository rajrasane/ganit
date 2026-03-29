'''2]ii) Write a Python program to apply scaling transformation to a square and plot it. '''

import matplotlib.pyplot as plt

# Original square
x = [0,1,1,0,0]
y = [0,0,1,1,0]

# Scaling (sx=2, sy=3)
x_new = [2*i for i in x]
y_new = [3*i for i in y]

# Plot
plt.plot(x, y, label="Original")
plt.plot(x_new, y_new, label="Scaled")

plt.legend()
plt.title("Scaling of Square")
plt.show()