import numpy as np
from matplotlib import pyplot as plt


survey = {'Понедельник': 12, 'Вторник': 18, 'Среда': 25, 'Четверг': 20, 'Пятница': 30, 'Суббота': 40, 'Воскресенье': 35} 
colors = plt.cm.viridis(np.linspace(0, 1, len(survey)))

fig, ax = plt.subplots(figsize = (10, 6))

ax.bar(survey.keys(), survey.values(), color = colors, edgecolor = 'black')
ax.axhline(y = np.mean(list(survey.values())), color = 'r', linestyle = '--', label = f'Среднее = {round(np.mean(list(survey.values())), 1)}')
ax.text(6.5, np.mean(list(survey.values())) + 1, f'Среднее = {round(np.mean(list(survey.values())), 1)}', color = 'r')

ax.set_xlabel('День недели')
ax.set_ylabel('количество ответов')

ax.grid(alpha = 0.5, axis = 'x')
ax.legend()
ax.set_title('Результаты опроса по дням недели')

fig.savefig('Lab2/ex3.png')