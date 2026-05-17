import numpy as np
from matplotlib import pyplot as plt


numbers = np.random.randn(1000)

fig, ax = plt.subplots(figsize = (6, 6))
ax.hist(numbers, bins=30, color='skyblue', edgecolor='black')
ax.axvline(x=np.mean(numbers), color='red', linestyle='--', label=f'Среднее = {round(np.mean(numbers), 2)}')

ax.set_xlabel('Значение')
ax.set_ylabel('Частота')

ax.grid(alpha=0.5)
ax.legend()
ax.set_title('Гистограмма нормального распределения')
fig.savefig('Lab2/ex2_1.png')

numbers_1 = np.random.randn(1000)
numbers_2 = np.random.randn(1000) + 2

fig, ax = plt.subplots(figsize = (6, 6))

ax.hist(numbers_1, bins=30, color='blue', alpha=0.5, label='Среднее 0')
ax.hist(numbers_2, bins=30, color='orange', alpha=0.5, label='Среднее 2')

ax.set_xlabel('Значение')
ax.set_ylabel('Частота')

ax.grid(alpha=0.5)
ax.legend()
ax.set_title('Сравнение двух распределений')
fig.savefig('Lab2/ex2_2.png')