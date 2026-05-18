from scipy.linalg import solve
import numpy as np


A = [[2, -1, 0], [-1, 2, -1], [0, -1, 2]] 
b = [5, 0, -5] 
x = solve(A, b) 

print(A @ x - b)