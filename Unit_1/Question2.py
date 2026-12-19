# Name: Tamanna Sindhu
# Roll No: 11513
# Unit: 1
# Question No: 2

# Accept paragraph and password
paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter a candidate password: ")

# Word and sentence count
words = paragraph.split()
word_count = len(words)

sentence_count = 0
for ch in paragraph:
    if ch in ".!?":
        sentence_count += 1

print("\n===== TEXT ANALYSIS REPORT =====")
print("Word Count:", word_count)
print("Sentence Count:", sentence_count)

# Character breakdown
upper = lower = digits = special = spaces = 0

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

# Palindrome words
palindromes = []

for word in words:
    clean = word.strip(".,!?;:").lower()

    if len(clean) > 1 and clean == clean[::-1]:
        palindromes.append(clean)

print("\nPalindrome Words:", palindromes)

# Reverse each word using slicing
reversed_words = []

for word in words:
    reversed_words.append(word[::-1])

print("Reversed Words:", " ".join(reversed_words))

# Masked preview
masked_words = []

for word in words:
    if "@" in word:
        parts = word.split("@", 1)
        name = parts[0]
        domain = parts[1]

        if len(name) > 1:
            masked = name[0] + "*" * (len(name) - 1)
        else:
            masked = "*"

        masked_words.append(masked + "@" + domain)

    elif sum(ch.isdigit() for ch in word) >= 7:
        count = sum(ch.isdigit() for ch in word)
        masked = ""
        remaining = count - 4

        for ch in word:
            if ch.isdigit() and remaining > 0:
                masked += "*"
                remaining -= 1
            else:
                masked += ch

        masked_words.append(masked)

    else:
        masked_words.append(word)

print("\nMasked Preview:")
print(" ".join(masked_words))

# Password security evaluation
rules = [
    len(password) >= 10,
    any(ch.isupper() for ch in password) and
    any(ch.islower() for ch in password),
    any(ch.isdigit() for ch in password),
    any(not ch.isalnum() and not ch.isspace()
        for ch in password),
    not any(ch.isspace() for ch in password)
]

rule_names = [
    "Length >= 10",
    "Mixed uppercase and lowercase",
    "Contains a digit",
    "Contains a symbol",
    "No spaces"
]

score = 0

print("\n===== PASSWORD SECURITY REPORT =====")

for i in range(5):
    if rules[i]:
        print(rule_names[i], ": PASS")
        score += 1
    else:
        print(rule_names[i], ": FAIL")

print("Password Strength:", score, "/ 5")

if score == 5:
    print("Strength: Strong")
elif score >= 3:
    print("Strength: Moderate")
else:
    print("Strength: Weak")
