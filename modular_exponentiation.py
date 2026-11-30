#Inputs
m = int(input("Base:")) # Base
e = int(input("Exponent:")) # Exponent
n = int(input("Modulus:"))  # Modulus

# 1.Decompose e into powers of 2
binary_string = bin(e)[2:]
reversed_binary = binary_string[::-1]


result = 1  # This will store our final combined answer
current_power_val = m % n  # This starts as m^1, then becomes m^2...

# --- Steps 2,3,4
for i in range(len(reversed_binary)):
    bit = reversed_binary[i]
    power_of_2 = 2 ** i
    # If the binary digit is 1, we 'Combine' it (Step 4)
    if bit == '1':
        result = (result * current_power_val) % n
    # Square the value for the next step (Step 2,3)
    current_power_val = (current_power_val * current_power_val) % n

# --- FINAL OUTPUT ---
print("-" * 30)
print(f"Final Result of {m}^{e} (mod {n}) is: {result}")