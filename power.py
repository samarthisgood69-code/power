# Take inputs from the user
base = float(input("Enter the base number: "))
exponent = int(input("Enter the exponent (n): "))
result = 1.0

# If the exponent is negative, handle the fractional conversion
abs_exponent = abs(exponent)

for _ in range(abs_exponent):
    result *= base

# Adjust result if exponent was originally negative
if exponent < 0:
    result = 1 / result

print(f"{base} raised to the power {exponent} is: {result}")
