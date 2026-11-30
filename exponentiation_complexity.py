import numpy as np
import matplotlib.pyplot as plt
#range
k = np.linspace(0, 10, 1000)

# 2. Calculate the functions
y_base= k
y_linear = 2 * k
y_exponential = 2 ** k

# 3. Create the plot
plt.figure(figsize=(10, 6))

# Plot lines without markers
plt.plot(k, y_base, label=r'Base Line Bit Length $O(k)$', color='green', linewidth=2)
plt.plot(k, y_linear, label=r'Square with Multiplication Algorithm $O(2k)$', color='blue', linewidth=2)
plt.plot(k, y_exponential, label=r'Naive iterative Multiplication Algorithm $O(2^k)$', color='red', linewidth=2)
# 4. Formatting
plt.xlabel('Number of bits k', fontsize=18)
plt.ylabel('Number of operations (multiplications) needed',fontsize=18)
plt.legend()
plt.grid(True, linestyle='--', alpha=0.7)
plt.show()