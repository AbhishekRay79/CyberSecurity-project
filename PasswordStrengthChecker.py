import re
import hashlib
import secrets
import string

def check_strength(password):
    strength = 0

    if len(password) >= 8:
        strength += 1
    if re.search("[0-9]", password):
        strength += 1
    if re.search("[A-Z]", password):
        strength += 1
    if re.search("[a-z]", password):
        strength += 1
    if re.search("[@#$%^&+=!]", password):
        strength += 1

    levels = {
        1: "Very Weak",
        2: "Weak",
        3: "Medium",
        4: "Strong",
        5: "Very Strong"
    }

    return levels.get(strength, "Very Weak")


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def generate_password(length=12):
    chars = string.ascii_letters + string.digits + "@#$%^&*!"
    return ''.join(secrets.choice(chars) for _ in range(length))


# Demo call
pwd = input("Enter a password: ")
print("Strength:", check_strength(pwd))
print("SHA-256 Hash:", hash_password(pwd))
print("Generated Strong Password:", generate_password())
