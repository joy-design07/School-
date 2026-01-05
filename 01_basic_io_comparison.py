"""
Basic Input/Output and Comparison Programs
"""

# 1. Input a welcome message and display it
print("=" * 50)
print("1. Welcome Message")
print("=" * 50)
welcome_msg = input("Enter a welcome message: ")
print(f"Welcome: {welcome_msg}\n")


# 2. Input two numbers and display the larger/smaller number
print("=" * 50)
print("2. Compare Two Numbers")
print("=" * 50)
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if num1 > num2:
    larger = num1
    smaller = num2
elif num2 > num1:
    larger = num2
    smaller = num1
else:
    print("Both numbers are equal!")
    larger = smaller = num1

print(f"Larger number: {larger}")
print(f"Smaller number: {smaller}\n")


# 3. Input three numbers and display the largest/smallest number
print("=" * 50)
print("3. Compare Three Numbers")
print("=" * 50)
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))

largest = max(a, b, c)
smallest = min(a, b, c)

print(f"Largest number: {largest}")
print(f"Smallest number: {smallest}\n")
