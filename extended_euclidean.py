#Inputs
e = 17
phi = 3120

# We track the remainders (r) and the coefficients for 'e' (x)
# 'a' and 'b' will perform the standard Euclidean Algorithm
a = phi
b = e

# x0 and x1 track the coefficients for Bézout's identity
x0 = 0  # This represents the coefficient of 'e' for the value 'a'
x1 = 1  # This represents the coefficient of 'e' for the value 'b'

#The Euclidean Loop
while b > 0:
    # Calculate quotient and remainder
    q = a // b
    remainder = a % b
    # Update remainders
    a = b
    b = remainder
    # This calculates how many 'e's make up the current remainder
    next_x = x0 - q * x1
    x0 = x1
    x1 = next_x

#Results
gcd = a
d = x0
if gcd != 1:
    print("Inverse does not exist")
else:
    #4. Convert Negative to Positive
    if d < 0:
        d = d + phi

    print(f"The final Multiplicative Inverse is: {d}")