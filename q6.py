# Q6 – Functions 
# Write separate functions for the following:

# 1. find_factorial(n)

def find_factorial(n):
    if n < 0:
        return "Factorial is not defined for negative numbers."
    elif n == 0 or n == 1:
        return 1
    else:
        factorial = 1
        for i in range(2, n + 1):
            factorial *= i
        return factorial

    
# 2. check_prime(n)

def check_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
# 3. find_largest(a, b, c)

def find_largest(a, b, c):
    return max(a, b, c)
# 4. sum_of_list(numbers)

def sum_of_list(numbers):
    return sum(numbers)
# 5. count_vowels(text)

def count_vowels(text):
    vowels = "aeiouAEIOU"
    return sum(1 for char in text if char in vowels)

# Call each function with user input and display the result

n = int(input("Enter a number to find its factorial: "))