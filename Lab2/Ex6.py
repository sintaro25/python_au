import numpy as np 
import matplotlib.pyplot as plt


print(plt.style.available)
plt.style.use('ggplot')
plt.rcParams['font.size'] = 14
plt.figure(figsize=(10, 6))

x = np.linspace(0, 2 * np.pi, 100)
y1 = np.sin(x)
y2 = np.cos(x)

plt.plot(x, y1, label='sin(x)')
plt.plot(x, y2, label='cos(x)')
plt.xlabel('x')
plt.ylabel('y')
plt.title('График с изменненым стилем')
plt.legend()
plt.grid(alpha=0.5)
plt.savefig('Lab2/ex6.png')