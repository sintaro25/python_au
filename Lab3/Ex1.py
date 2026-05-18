import numpy as np 
import pandas as pd 
from scipy.optimize import curve_fit
import matplotlib.pyplot as plt

A = 2.5
gamma = 0.3
omega = 5.0
phi = 0.5
t = np.linspace(0, 10, 200)

def model(t, A, gamma, omega, phi):
    return A * np.exp(-gamma * t) * np.cos(omega * t + phi)

x = model(t, A, gamma, omega, phi)
noise = np.random.normal(0, 0.1, size=t.shape)
x_noisy = x + noise

df = pd.DataFrame({'t': t, 'x': x_noisy})
df.to_csv('Lab3/damped_oscillation.csv', index=False)

df = pd.read_csv('Lab3/damped_oscillation.csv')
popt, pcov = curve_fit(model, df['t'], df['x'], p0=[1, 1, 1, 0])
print(np.sqrt(np.diag(pcov)))  # pcov - массив дисперсий

plt.scatter(df['t'], df['x'], label='Noisy Data', color='red', s=10)
plt.plot(t, model(t, *popt), label='Fitted Curve', color='blue')
plt.xlabel('Time, s')
plt.ylabel('Displacement, m')
plt.title('Damped Oscillations')
plt.legend()
plt.savefig('Lab3/damped_oscillation.png')
