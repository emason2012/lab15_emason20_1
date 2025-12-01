"""Spiral"""


import numpy as np
import matplotlib.pyplot as plt


theta = np.linspace(0, 6 * np.pi, 1000)  

a = 0
b = 0.2
r = a + b * theta

"""Convert to x and y"""
x = r * np.cos(theta)
y = r * np.sin(theta)

# Plot
plt.figure(figsize=(6, 6))
plt.plot(x, y)
plt.title("Spiral")
plt.xlabel("x")
plt.ylabel("y")
plt.axis("equal")   
plt.grid(True)

plt.show()