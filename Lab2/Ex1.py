from matplotlib import pyplot as plt
import numpy as np


numbers_x = np.random.rand(1, 50) * 10 
numbers_y = np.random.rand(1, 50) * 10

fig, ax = plt.subplots()
graph = ax.scatter(numbers_x, numbers_y, s=numbers_x * 5, c=numbers_y, label='Случайные точки')

fig.colorbar(graph)
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_xlim(-1, 11)
ax.set_ylim(-1, 11)

ax = plt.plot((0, 10), (0,10), color='red', label='y = x')

plt.grid(alpha=0.5)
plt.legend(loc='upper left')

plt.savefig('Lab2/ex1.png')