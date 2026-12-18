
import math
import string
import random

# Common passwords
common_passwords = [
    "admin",
    "123456",
    "password",
    "12345678",
    "qwerty"
]


# Generate stronger alternatives
def generate_suggestions(password):

    suggestions = []

    symbols = "!@#$%^&*"

    for i in range(3):

        # Modify original password
        new_password = password.capitalize()

        # Add uppercase, number and special characters
        new_password += random.choice(string.ascii_uppercase)
        new_password += str(random.randint(10, 99))
        new_password += random.choice(symbols)

        # Shuffle characters
        password_list = list(new_password)
        random.shuffle(password_list)

        new_password = "".join(password_list)

        suggestions.append(new_password)

    return suggestions


# Password strength checker
def check_password(password):

    length = len(password)
    pool = 0

    if any(c.islower() for c in password):
        pool += 26

    if any(c.isupper() for c in password):
        pool += 26

    if any(c.isdigit() for c in password):
        pool += 10

    if any(c in string.punctuation for c in password):
        pool += len(string.punctuation)

    # Entropy calculation
    entropy = 0

    if pool > 0:
        entropy = length * math.log2(pool)

    # Score calculation
    score = 0

    if length >= 8:
        score += 20

    if length >= 12:
        score += 20

    if any(c.islower() for c in password):
        score += 10

    if any(c.isupper() for c in password):
        score += 10

    if any(c.isdigit() for c in password):
        score += 10

    if any(c in string.punctuation for c in password):
        score += 10

    # Common password detection
    if password.lower() in common_passwords:
        score = 0

    # Determine strength
    if score < 40:
        strength = "Weak"

    elif score < 60:
        strength = "Moderate"

    elif score < 80:
        strength = "Strong"

    else:
        strength = "Very Strong"

    # Display results
    print("\n===== PASSWORD ANALYSIS =====")

    print("Password Length:", length)
    print("Password Entropy:", round(entropy, 2))
    print("Password Score:", score, "/ 100")
    print("Password Strength:", strength)

    # Generate suggestions if password is weak
    if score < 60:

        print("\n===== STRONGER PASSWORD SUGGESTIONS =====")

        suggestions = generate_suggestions(password)

        for i, suggestion in enumerate(suggestions, 1):
            print(f"{i}. {suggestion}")

    else:
        print("\nYour password is reasonably strong!")


# Main program
print("================================")
print("     PASSWORD STRENGTH CHECKER")
print("================================")

password = input("\nEnter your password: ")

check_password(password)
