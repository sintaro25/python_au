from scipy.integrate import quad
import numpy as np


def rho(x):
    return 2 + np.sin(x)

f_numer = lambda x: x * rho(x)
f_denom = lambda x: rho(x)
print('x_c = ', quad(f_numer, 0, 10)[0] / quad(f_denom, 0, 10)[0])