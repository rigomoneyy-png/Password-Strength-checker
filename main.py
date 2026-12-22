import random
import string
import re

COMMON_PASSWORDS = ["123456", "password", "12345678", "qwerty",
"123456789", "12345", "1234", "111111", "1234567",
"dragon", "123123", "admin", "letmein", "welcome", "monkey"]

def check_password(password):
    score = 0
    feedback = []
    length = len(password)

    if length >= 16:
        score += 40
    elif length >= 12:
        score += 30
    elif length >= 8:
        score += 20
    else:
        feedback.append("Make it at least 12 characters long")

    if re.search(r"[A-Z]", password):
        score += 15
    else:
        feedback.append("Add an UPPERCASE letter (A-Z)")

    if re.search(r"[a-z]", password):
        score += 15
    else:
        feedback.append("Add a lowercase letter (a-z)")

    if re.search(r"[0-9]", password):
        score += 15
    else:
        feedback.append("Add a NUMBER (0-9)")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 15
    else:
        feedback.append("Add a SYMBOL (!@#$%)")

    if password.lower() in COMMON_PASSWORDS:
        score = 5
        feedback.append("This is one of the most hacked passwords!")

    if score > 100:
        score = 100

    if score <= 40:
        strength = "WEAK"
        crack_time = "Instantly - seconds"
    elif score <= 70:
        strength = "MEDIUM"
        crack_time = "A few hours to a few days"
    else:
        strength = "STRONG"
        crack_time = "Hundreds of years - safe!"

    return score, strength, crack_time, feedback

def generate_password():
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    return "".join(random.choice(chars) for _ in range(16))

print("=== PASSWORD STRENGTH CHECKER ===")
print("Type 'generate' for a strong password")
print("Type 'exit' to quit\n")

while True:
    user_input = input("Enter a password: ")

    if user_input.lower() == "exit":
        print("Bye! Stay safe online")
        break

    if user_input.lower() == "generate":
        new_pass = generate_password()
        print(f"\nYour new password is: {new_pass}\n")
        user_input = new_pass

    score, strength, crack_time, feedback = check_password(user_input)

    print(f"\nPassword: {'*' * len(user_input)}")
    print(f"Score: {score}/100")
    print(f"Strength: {strength}")
    print(f"Time to crack: {crack_time}")

    if feedback:
        print("\nHow to make it stronger:")
        for tip in feedback:
            print("- " + tip)
    else:
        print("\nPerfect password! No changes needed.")
    print("\n" + "-"*35 + "\n")
