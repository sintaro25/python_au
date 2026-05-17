import numpy as np
import matplotlib.pyplot as plt


x = np.linspace(-3, 3, 50)
y = np.linspace(-3, 3, 50)
X, Y = np.meshgrid(x, y)
Z = np.exp(-(X**2 + Y**2))
print(Z)


fig, ax = plt.subplots(1, 2, figsize=(16, 6))

plot1 = ax[0].contour(X, Y, Z, levels=10)
ax[0].grid(alpha=0.5)
ax[0].set_title('Контурный график')
ax[0].set_xlabel('x')
ax[0].set_ylabel('y')
fig.colorbar(plot1, ax=ax[0])

plot2 = ax[1].contourf(X, Y, Z, levels=10)
ax[1].grid(alpha=0.5)
ax[1].set_title('Заливной контурный график')
ax[1].set_xlabel('x')
ax[1].set_ylabel('y')
fig.colorbar(plot2, ax=ax[1])

fig.savefig('Lab2/ex4.png')