# Name: Arjun Kumar Mahato
# Roll No: RU-25-10269
# Unit: 1
# Question: 1.2

text = input("Enter a paragraph: ")
password = input("Enter a candidate password: ")

words = text.split()
sentences = [s for s in text.replace("!", ".").replace("?", ".").split(".") if s.strip()]

upper = lower = digits = special = spaces = 0
for ch in text:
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

palindromes = []
for word in words:
    clean = word.lower().strip(".,!?;:")
    if len(clean) > 1 and clean == clean[::-1]:
        palindromes.append(word)

reversed_words = [word[::-1] for word in words]

print("\n--- TEXT REPORT ---")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special symbols:", special)
print("Spaces:", spaces)
print("Palindrome words:", palindromes)
print("Reversed words:", reversed_words)

email = input("\nEnter an email to mask: ")
if "@" in email:
    name, domain = email.split("@", 1)
    masked = name[0] + "*" * max(0, len(name) - 1) + "@" + domain if name else "*" + "@" + domain
else:
    masked = email
print("Masked value:", masked)

checks = [
    len(password) >= 10,
    any(c.isupper() for c in password) and any(c.islower() for c in password),
    any(c.isdigit() for c in password),
    any(not c.isalnum() and not c.isspace() for c in password),
    not any(c.isspace() for c in password)
]
print("\nPassword strength:", sum(checks), "/ 5")
for number, result in enumerate(checks, 1):
    print("Rule", number, ":", "Passed" if result else "Failed")
