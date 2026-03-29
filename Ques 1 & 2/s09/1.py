'''1]i) Write a Python program to plot a pie chart of 5 categories. '''

import matplotlib.pyplot as plt

labels = ['A', 'B', 'C', 'D', 'E']
sizes = [10, 20, 30, 25, 15]

plt.pie(sizes, labels=labels)
plt.title("Pie Chart")
plt.show()