# Question 1 (# Text Forensics & Password Policy Auditor - Data Types, Type Casting, Operators, Loops & Jump Statements)
# Accept a multi-word paragraph and a candidate password. Using string slicing and built-in string methods, generate a report showing: word/sentence count, character breakdown (uppercase, lowercase, digits, special symbols, spaces), palindrome words, reversed words, and a masked preview (e.g., email/phone masking). Evaluate the password against 5 security rules (length ≥ 10, mixed case, digit, symbol, no spaces) and assign a strength score out of 5.

# String Analysis and Password Security Checker

# Input
paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter candidate password: ")

# Word and Sentence Count
words = paragraph.split()
word_count = len(words)
sentence_count = paragraph.count('.') + paragraph.count('!') + paragraph.count('?')

print("\n===== TEXT REPORT =====")
print("Word Count:", word_count)
print("Sentence Count:", sentence_count)
print("Character Count:", len(paragraph))

# Character Breakdown
uppercase = 0
lowercase = 0
digits = 0
special = 0
spaces = 0

for ch in paragraph:
    if ch.isupper():
        uppercase += 1
    elif ch.islower():
        lowercase += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

print("\n===== CHARACTER BREAKDOWN =====")
print("Uppercase:", uppercase)
print("Lowercase:", lowercase)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

# Palindrome Words
print("\n===== PALINDROME WORDS =====")

for word in words:
    clean = word.strip(".,!?;:").lower()
    if len(clean) > 1 and clean == clean[::-1]:
        print(clean)

# Reversed Words
print("\n===== REVERSED WORDS =====")

for word in words:
    print(word[::-1], end=" ")

print()

# Masked Preview (Paragraph)
print("\n===== MASKED PREVIEW =====")

preview = paragraph
masked = ""

for ch in preview:
    if ch.isalnum():
        masked += "*"
    else:
        masked += ch

print("Original Preview:", preview)
print("Masked Preview:", masked)

# Password Security Check
print("\n===== PASSWORD SECURITY =====")

score = 0

# Rule 1: Length >= 10
if len(password) >= 10:
    score += 1
    print("Length: Passed")
else:
    print("Length: Failed")

# Rule 2: Mixed Case
if any(ch.isupper() for ch in password) and any(ch.islower() for ch in password):
    score += 1
    print("Mixed Case: Passed")
else:
    print("Mixed Case: Failed")

# Rule 3: Digit
if any(ch.isdigit() for ch in password):
    score += 1
    print("Digit: Passed")
else:
    print("Digit: Failed")

# Rule 4: Symbol
if any(not ch.isalnum() and not ch.isspace() for ch in password):
    score += 1
    print("Symbol: Passed")
else:
    print("Symbol: Failed")

# Rule 5: No Spaces
if not any(ch.isspace() for ch in password):
    score += 1
    print("No Spaces: Passed")
else:
    print("No Spaces: Failed")

# Password Strength
print("\n===== PASSWORD RESULT =====")
print("Security Score:", score, "/ 5")

if score == 5:
    print("Strength: Strong")
elif score >= 3:
    print("Strength: Medium")
else:
    print("Strength: Weak")


# OUTPUT

# ===== TEXT REPORT =====
# Word Count: 5
# Sentence Count: 0
# Character Count: 24

# ===== CHARACTER BREAKDOWN =====
# Uppercase: 3
# Lowercase: 16
# Digits: 0
# Special Symbols: 1
# Spaces: 4

# ===== PALINDROME WORDS =====

# ===== REVERSED WORDS =====
# yM eman si ihor@A ladnaM 

# ===== MASKED PREVIEW =====
# Original Preview: My name is A@rohi Mandal
# Masked Preview: ** **** ** *@**** ******

# ===== PASSWORD SECURITY =====
# Length: Passed
# Mixed Case: Failed
# Digit: Passed
# Symbol: Passed
# No Spaces: Passed

# ===== PASSWORD RESULT =====
# Security Score: 4 / 5
# Strength: Medium