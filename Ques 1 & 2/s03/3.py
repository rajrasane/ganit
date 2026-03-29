'''2]i) Write a Python program to draw a star shape using line plotting  . '''
import matplotlib.pyplot as plt
x = [0,1,2,0.5,1.5,0]
y = [0,2,0,1.5,1.5,0]
plt.plot(x,y,marker='o')
plt.grid()
plt.show() 