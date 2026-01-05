"""
Number Properties Programs
"""

import math


# Function to check if a number is perfect
def is_perfect(num):
    if num <= 0:
        return False
    divisors_sum = 0
    for i in range(1, num):
        if num % i == 0:
            divisors_sum += i
    return divisors_sum == num


# Function to check if a number is Armstrong
def is_armstrong(num):
    num_str = str(num)
    power = len(num_str)
    sum_digits = sum(int(digit) ** power for digit in num_str)
    return sum_digits == num


# Function to check if a number is palindrome
def is_palindrome(num):
    num_str = str(num)
    return num_str == num_str[::-1]


# Function to check if a number is prime
def is_prime(num):
    if num < 2:
        return False
    if num == 2:
        return True
    if num % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(num)) + 1, 2):
        if num % i == 0:
            return False
    return True


# Function to generate Fibonacci series
def fibonacci(n):
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    
    fib = [0, 1]
    for i in range(2, n):
        fib.append(fib[i-1] + fib[i-2])
    return fib


# Function to find GCD
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


# Function to find LCM
def lcm(a, b):
    return abs(a * b) // gcd(a, b) if a != 0 and b != 0 else 0


# 1. Check if number is perfect, Armstrong, or palindrome
print("=" * 50)
print("1. Check Perfect, Armstrong, or Palindrome")
print("=" * 50)
num = int(input("Enter a number: "))

if is_perfect(num):
    print(f"{num} is a perfect number")
else:
    print(f"{num} is NOT a perfect number")

if is_armstrong(num):
    print(f"{num} is an Armstrong number")
else:
    print(f"{num} is NOT an Armstrong number")

if is_palindrome(num):
    print(f"{num} is a palindrome")
else:
    print(f"{num} is NOT a palindrome")
print()


# 2. Check if number is prime or composite
print("=" * 50)
print("2. Check Prime or Composite")
print("=" * 50)
num = int(input("Enter a number: "))
if num < 2:
    print(f"{num} is neither prime nor composite")
elif is_prime(num):
    print(f"{num} is a prime number")
else:
    print(f"{num} is a composite number")
print()


# 3. Display Fibonacci series
print("=" * 50)
print("3. Fibonacci Series")
print("=" * 50)
n = int(input("Enter number of terms: "))
fib_series = fibonacci(n)
print(f"Fibonacci series with {n} terms: {', '.join(map(str, fib_series))}")
print()


# 4. GCD and LCM
print("=" * 50)
print("4. GCD and LCM")
print("=" * 50)
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print(f"GCD of {a} and {b}: {gcd(a, b)}")
print(f"LCM of {a} and {b}: {lcm(a, b)}")
print()





