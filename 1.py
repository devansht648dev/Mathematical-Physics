
import numpy as np
import matplotlib.pyplot as plt

# Define the function and its true derivative 
def f(x):
    return np.sin(x)

def df_true(x):
    return np.cos(x)

# Point of intersection
x0 = np.pi / 4 # 45 degrees

# Range of step sizes
h_values = np.logspace(-16, -1, 100)

# Store errors
error_left = []
error_right = []
error_central = []

# Compute errors for each h
for h in h_values:
    df_left = (f(x0) - f(x0 - h)) / h
    df_right = (f(x0 + h) - f(x0)) / h
    # Correct parentheses for central difference
    df_central = (f(x0 + h) - f(x0 - h)) / (2 * h)
    true_val = df_true(x0)
    
    error_left.append(abs(df_left - true_val))
    error_right.append(abs(df_right - true_val))
    error_central.append(abs(df_central - true_val))

# Plot function and derivative
x = np.linspace(0, 2 * np.pi, 500)
plt.figure(figsize=(10, 4))
plt.plot(x, f(x), 'b-', label='f(x)=sin(x)')
plt.plot(x, df_true(x), 'r--', label="f'(x)=cos(x)")
plt.title('Function and its Derivative')
plt.xlabel('x')
plt.ylabel('value')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# Plot errors vs step size on log-log scale 
plt.figure(figsize=(10, 6))
plt.loglog(h_values, error_left, 'r-', label='Left Difference')
plt.loglog(h_values, error_right, 'g--', label='Right Difference')
plt.loglog(h_values, error_central, 'b-', label='Central Difference')
plt.title('Error vs step size (log-log plot)')
plt.xlabel('step size h')
plt.ylabel('absolute error')
plt.legend()
plt.grid(True, which='both', linestyle=':')
plt.tight_layout()

plt.show()
