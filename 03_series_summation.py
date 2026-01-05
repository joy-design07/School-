"""

Series Summation Programs
"""

# Helper function to calculate factorial
def factorial(n):
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


# Series 1: 1 + x + x² + x³ + x⁴ + ... + xⁿ
print("=" * 50)
print("Series 1: 1 + x + x² + x³ + x⁴ + ... + xⁿ")
print("=" * 50)
x = float(input("Enter value of x: "))
n = int(input("Enter value of n: "))
sum_series1 = 0
for i in range(n + 1):
    sum_series1 += x ** i
print(f"Sum of series: {sum_series1}\n")


# Series 2: 1 - x + x² - x³ + x⁴ - ... + xⁿ (alternating)
print("=" * 50)
print("Series 2: 1 - x + x² - x³ + x⁴ - ... + xⁿ")
print("=" * 50)
x = float(input("Enter value of x: "))
n = int(input("Enter value of n: "))
sum_series2 = 0
for i in range(n + 1):
    if i % 2 == 0:
        sum_series2 += x ** i
    else:
        sum_series2 -= x ** i
print(f"Sum of series: {sum_series2}\n")


# Series 3: x + x²/2 + x³/3 + x⁴/4 + ... + xⁿ/n
print("=" * 50)
print("Series 3: x + x²/2 + x³/3 + x⁴/4 + ... + xⁿ/n")
print("=" * 50)
x = float(input("Enter value of x: "))
n = int(input("Enter value of n: "))
sum_series3 = 0
for i in range(1, n + 1):
    sum_series3 += (x ** i) / i
print(f"Sum of series: {sum_series3}\n")


# Series 4: x + x²/2! + x³/3! + x⁴/4! + ... + xⁿ/n!
print("=" * 50)
print("Series 4: x + x²/2! + x³/3! + x⁴/4! + ... + xⁿ/n!")
print("=" * 50)
x = float(input("Enter value of x: "))
n = int(input("Enter value of n: "))
sum_series4 = 0
for i in range(1, n + 1):
    sum_series4 += (x ** i) / factorial(i)
print(f"Sum of series: {sum_series4}\n")






