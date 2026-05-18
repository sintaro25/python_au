from scipy.interpolate import interp1d
import numpy as np
import matplotlib.pyplot as plt


time = np.array([0, 2, 5, 7, 10])
temp = np.array([20, 25, 32, 35, 30])

f_linear = interp1d(time, temp, kind='linear')
f_quadratic = interp1d(time, temp, kind='quadratic')
f_cubic = interp1d(time, temp, kind='cubic')

print(f_linear([1, 3, 6, 8]))

t = np.linspace(0, 10, 100)

plt.figure(figsize=(10, 8))

plt.scatter(time, temp)
plt.plot(t, f_linear(t), color='red', label='Linear Fit')
plt.plot(t, f_quadratic(t), color='blue', label='Quadratic Fit')
plt.plot(t, f_cubic(t), color='green', label='Cubic Fit')

plt.legend()
plt.savefig('Lab3/ex3.png')