# Task 2: Using the Math Module for Calculations
import math

# Ask the user for input
number = float(input("Enter a number: "))

# Calculate square root, natural logarithm, and sine
sqrt_val = math.sqrt(number)
log_val = math.log(number)
sine_val = math.sin(number)

# Display results
print(f"Square root of {number} is {sqrt_val}")
print(f"Natural logarithm (log base e) of {number} is {log_val}")
print(f"Sine of {number} (in radians) is {sine_val}")
