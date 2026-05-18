from scipy.integrate import solve_ivp
import numpy as np
import matplotlib.pyplot as plt


def dNdt(t, N):
    return -0.1 * N

sol = solve_ivp(dNdt, [0, 50], [1000], t_eval=np.linspace(0, 50, 100))
N_analytical = 1000 * np.exp(-0.1 * sol.t)

print(np.max(np.abs(sol.y[0] - N_analytical)))

plt.plot(sol.t, sol.y[0], label='Numerical')
plt.plot(sol.t, N_analytical, label='Analytical')
plt.text(20, 400, s=f'Max error = {np.max(np.abs(sol.y[0] - N_analytical))}')

plt.legend()
plt.savefig('Lab3/ex4.png')

