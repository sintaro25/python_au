import numpy as np
import matplotlib.pyplot as plt


fig, ax = plt.subplots(2, 2, figsize=(12, 10))

x = np.linspace(0, 2 * np.pi, 100)
y = np.sin(x)

ax[0, 0].plot(x, y)
ax[0, 0].set_xlabel('x')
ax[0, 0].set_ylabel('sin(x)')
ax[0, 0].set_title('sin(x)')
ax[0, 0].grid(alpha=0.5)

x = np.random.rand(50)
y = np.random.rand(50)
ax[0, 1].scatter(x, y, color='red')
ax[0, 1].set_title('Случайные точки')
ax[0, 1].set_xlabel('x')
ax[0, 1].set_ylabel('y')

x = np.random.randn(1000)
ax[1, 0].hist(x, bins=30, color='green', edgecolor='black')
ax[1, 0].set_title('Гистограмма')
ax[1, 0].set_xlabel('Значение')
ax[1, 0].set_ylabel('Частота')

x = np.linspace(-2, 2, 50)
y = np.linspace(-2, 2, 50)
X, Y = np.meshgrid(x, y)
Z = np.exp(-(X**2 + Y**2))
plot2 = ax[1, 1].contourf(X, Y, Z, levels=10)
ax[1, 1].grid(alpha=0.5)
ax[1, 1].set_title('Контурный график')
ax[1, 1].set_xlabel('x')
ax[1, 1].set_ylabel('y')
fig.colorbar(plot2, ax=ax[1, 1])

fig.savefig('Lab2/ex5.png')