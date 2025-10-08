import numpy as np
def acceptance_rejection_integration(func,a,b,M,N):
    """Integrate a funtion func over the interval [a,b] usiing the acceptance-rejection method.
    Parameters:
    func : callable
          The function to integrate
    a,b : float
         The integration limits
    M : float
       The maximum value of func(x) over [a,b]
    N : int
       Number of samples
    Returns:
    float
         Estimated integral value
         """
    count = 0
    for _ in range(N):
        x = np.random.uniform(a , b)
        y = np.random.uniform(0 , M)
        if y <= func(x):
            count += 1
            area  = (b - a)* M
            return area * count / N
# Example usage:
if __name__ == '__main__':
    f = lambda x: x ** 2 #function to integrate
    a, b = 0 , 1 #interval
    M = 1 #max value of f(x) on [0 , 1]
    N = 100000 # number of samples
    result = acceptance_rejection_integration(f , a , b ,M , N)
    print("Estimated integral value:", result)