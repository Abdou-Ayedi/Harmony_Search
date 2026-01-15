import numpy as np

def sphere_function(x):
    return np.sum(x ** 2)

def rastrigin_function(x):
    n = len(x)
    return 10 * n + np.sum(x**2 - 10 * np.cos(2 * np.pi * x))
