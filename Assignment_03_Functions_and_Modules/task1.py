# Task 1: Calculate Factorial Using a Function

def factorial(n):
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

# Sample call
sample_number = 5
print(f"The factorial of {sample_number} is {factorial(sample_number)}")
