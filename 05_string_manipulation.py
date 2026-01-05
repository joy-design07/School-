"""
String Manipulation Programs
"""

# 1. Count vowels, consonants, uppercase, lowercase characters
print("=" * 50)
print("1. Count Characters in String")
print("=" * 50)
text = input("Enter a string: ")

vowels = "aeiouAEIOU"
vowel_count = 0
consonant_count = 0
uppercase_count = 0
lowercase_count = 0

for char in text:
    if char.isalpha():  # Check if character is alphabetic
        if char.lower() in vowels:
            vowel_count += 1
        else:
            consonant_count += 1
        
        if char.isupper():
            uppercase_count += 1
        elif char.islower():
            lowercase_count += 1

print(f"Number of vowels: {vowel_count}")
print(f"Number of consonants: {consonant_count}")
print(f"Number of uppercase characters: {uppercase_count}")
print(f"Number of lowercase characters: {lowercase_count}")
print()


# 2. Check palindrome and convert case
print("=" * 50)
print("2. Check Palindrome and Convert Case")
print("=" * 50)
text = input("Enter a string: ")

# Check if palindrome (ignoring case)
text_lower = text.lower()
is_palindrome = text_lower == text_lower[::-1]

if is_palindrome:
    print(f"'{text}' is a palindrome")
else:
    print(f"'{text}' is NOT a palindrome")

# Convert case
converted = ""
for char in text:
    if char.isupper():
        converted += char.lower()
    elif char.islower():
        converted += char.upper()
    else:
        converted += char

print(f"Case converted string: {converted}")
print()




