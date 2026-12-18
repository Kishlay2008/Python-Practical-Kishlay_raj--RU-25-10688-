# Name : Kishlay Raj, ERP : RU-25-10688, UNIT : 1, Q : 1.2

import string

# Accept paragraph and password
paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter candidate password: ")

# 1. Word and Sentence Count
words = paragraph.split()
sentences = paragraph.count('.') + paragraph.count('!') + paragraph.count('?')

print("\n===== TEXT REPORT =====")
print("Word Count:", len(words))
print("Sentence Count:", sentences)
print("Total Characters:", len(paragraph))

# 2. Character Breakdown
upper = lower = digits = spaces = special = 0

for ch in paragraph:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

print("\n===== CHARACTER BREAKDOWN =====")
print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

# 3. Palindrome Words
palindromes = []

for word in words:
    clean = word.strip(string.punctuation).lower()

    if len(clean) > 1 and clean == clean[::-1]:
        palindromes.append(clean)

print("\nPalindrome Words:", palindromes)

# 4. Reversed Words
reversed_words = []

for word in words:
    reversed_words.append(word[::-1])

print("Reversed Words:", reversed_words)

# 5. Masked Preview
print("\n===== MASKED PREVIEW =====")

# Mask email-like text
for word in words:
    if '@' in word:
        email = word.strip(string.punctuation)
        if '@' in email:
            parts = email.split('@')
            username = parts[0]

            if len(username) > 2:
                masked = username[:2] + '*' * (len(username) - 2)
            else:
                masked = '*' * len(username)

            print("Masked Email:", masked + "@" + parts[1])

# Mask phone-like numbers
for word in words:
    number = ''.join(ch for ch in word if ch.isdigit())

    if len(number) == 10:
        print("Masked Phone:", number[:2] + "******" + number[-2:])

# 6. Password Security Check
print("\n===== PASSWORD SECURITY =====")

score = 0

rules = [
    (len(password) >= 10, "Length at least 10"),
    (any(ch.isupper() for ch in password) and
     any(ch.islower() for ch in password), "Mixed case"),
    (any(ch.isdigit() for ch in password), "Contains digit"),
    (any(ch in string.punctuation for ch in password), "Contains symbol"),
    (" " not in password, "No spaces")
]

for condition, description in rules:
    if condition:
        score += 1
        print(description, ": PASS")
    else:
        print(description, ": FAIL")

print("\nPassword Strength:", score, "/5")

if score == 5:
    print("Strength: Very Strong")
elif score >= 3:
    print("Strength: Medium")
else:
    print("Strength: Weak")
