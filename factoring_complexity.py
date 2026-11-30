import numpy as np
import matplotlib.pyplot as plt

# 1. Generate a range of bits (k)
k = np.linspace(1, 500, 1000)

# 2. Calculate the functions
y_pollard = 2**(k/4)
y_gnfs = np.exp(k**(1/3) * 1.9)

# Linear baseline
y_linear = k
# 3. Create the plot
plt.figure(figsize=(10, 6))
plt.plot(k, y_pollard, label=r'Pollard’s Rho $O(2^{n/4})$', color='blue', linewidth=2)
plt.plot(k, y_gnfs, label=r'General number field sieve', color='red', linewidth=2)
plt.plot(k, y_linear, label=r'Linear Baseline $O(n)$', color='green', linewidth=2)
# 4. Formatting
plt.yscale('log') # Essential for comparing exponential growth
plt.xlabel('Number of bits $k$', fontsize=16)
plt.ylabel('Operations (Log Scale)', fontsize=16)
plt.legend()
plt.grid(True, linestyle='--', alpha=0.7)
plt.show()