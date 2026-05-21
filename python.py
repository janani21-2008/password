import random
import string


def check_password_strength(password):

    if len(password) < 8:
        return "Weak Password"

    elif (
        any(char.islower() for char in password)
        and any(char.isupper() for char in password)
        and any(char.isdigit() for char in password)
        and any(char in string.punctuation for char in password)
    ):
        return "Strong Password"

    else:
        return "Medium Password"


def suggest_password():

    letters = string.ascii_letters
    digits = string.digits
    symbols = string.punctuation

    all_characters = letters + digits + symbols

    password = ''.join(random.choice(all_characters) for i in range(12))

    return password


password = input("Enter your password: ")


result = check_password_strength(password)

print("Password Strength:", result)


if result == "Weak Password":
    print("Suggested Strong Password:", suggest_password())