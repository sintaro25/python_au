import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

num = np.random.normal(50, 5, 500)

x = np.linspace(30, 70, 200)
curve_normal = stats.norm.pdf(x, np.mean(num), np.std(num))

stat, p = stats.normaltest(num)
if p > 0.05:
    print('Гипотеза о нормальномти не отвергается')

plt.hist(num, bins=30, density=True, alpha=0.6)
plt.plot(x, curve_normal)
plt.savefig('Lab3/ex6.png')