"""
Pattern Generation using Nested Loops
"""

# Pattern-1: Asterisks triangle
print("=" * 50)
print("Pattern-1: Asterisks Triangle")
print("=" * 50)
rows = int(input("Enter number of rows: "))
for i in range(1, rows + 1):
    print("*" * i)
print()


# Pattern-2: Decreasing numbers
print("=" * 50)
print("Pattern-2: Decreasing Numbers")
print("=" * 50)
rows = int(input("Enter number of rows: "))
for i in range(rows, 0, -1):
    for j in range(1, i + 1):
        print(j, end="")
    print()
print()


# Pattern-3: Alphabetical triangle
print("=" * 50)
print("Pattern-3: Alphabetical Triangle")
print("=" * 50)
rows = int(input("Enter number of rows: "))
for i in range(rows):
    for j in range(i + 1):
        print(chr(65 + j), end="")  # 65 is ASCII for 'A'
    print()
print()
