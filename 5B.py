import numpy as np
def f(x):
    return np.sin(x) #Example function 
a, b = 0 , np.pi
M = 1 #sin(x)<=1 on [0 , pi]
N = 100000
x = np.random.uniform(a , b , N)
y = np.random.uniform(0 , M , N)
accepted = y <= f(x)
l_estimate = (b-a) * M 
np.sum(accepted) / N
print("Estimated integral:", l_estimate)
