import secrets
import string
import getpass
from datetime import datetime

def get_password():
    password = getpass.getpass("Enter your password: ")
    return password


def check_length(password):
    if len(password) >= 12:
        print("✓ Excellent Length")
        return 3
    elif len(password) >= 8:
        print("✓ Good Length")
        return 2
    else:
        print("✗ Password is too short")
        return 0

def check_uppercase(password):
    for char in password:
        if char.isupper():
            print("✓ Uppercase Letter Found")
            return 1

    print("✗ No Uppercase Letter")
    return 0

def check_lowercase(password):
    for char in password:
        if char.islower():
            print("✓ Lowercase Letter Found")
            return 1

    print("✗ No Lowercase Letter")
    return 0

def check_number(password):
    for char in password:
        if char.isdigit():
            print("✓ Number Found")
            return 1

    print("✗ Number Not Found")
    return 0


def check_special_symbol(password):
    for char in password:
        if char in string.punctuation:
            print("✓ Special Symbol Found")
            return 2

    print("✗ No Special Symbol Found")
    return 0

def show_strength(password, score):

    uppercase = sum(1 for c in password if c.isupper())
    lowercase = sum(1 for c in password if c.islower())
    numbers = sum(1 for c in password if c.isdigit())
    special = sum(1 for c in password if c in string.punctuation)

    print("\n" + "=" * 45)
    print("PASSWORD SUMMARY")
    print("=" * 45)

    print(f"Password Length    : {len(password)}")
    print(f"Uppercase Letters  : {uppercase}")
    print(f"Lowercase Letters  : {lowercase}")
    print(f"Numbers            : {numbers}")
    print(f"Special Symbols    : {special}")
    print(f"Total Score        : {score}/8")

    if score <= 2:
        strength = "🔴 Very Weak"
    elif score <= 4:
        strength = "🟠 Weak"
    elif score <= 6:
        strength = "🟡 Medium"
    else:
        strength = "🟢 Strong"

    print("-" * 45)
    print(f"Password Strength  : {strength}")
    print("=" * 45)

def check_common_password(password):
    try:
        with open("common_passwords.txt", "r") as file:
            common_passwords = file.read().splitlines()

        if password.lower() in common_passwords:
            print("\n⚠ WARNING!")
            print("This is a very common password.")
            print("It can be guessed easily.")
            return True

        return False

    except FileNotFoundError:
        print("Common password database not found.")
        return False

def give_suggestions(password, is_common):

    print("\nSuggestions")
    print("-----------")

    suggestions = []

    if is_common:
        suggestions.append("- Do not use common passwords.")

    if len(password) < 12:
        suggestions.append("- Increase password length to at least 12 characters.")

    if not any(char.isupper() for char in password):
        suggestions.append("- Add at least one uppercase letter.")

    if not any(char.islower() for char in password):
        suggestions.append("- Add at least one lowercase letter.")

    if not any(char.isdigit() for char in password):
        suggestions.append("- Add at least one number.")

    if not any(char in string.punctuation for char in password):
        suggestions.append("- Add at least one special symbol.")

    if len(suggestions) == 0:
        print("Excellent! Your password follows all recommended practices.")
    else:
        for suggestion in suggestions:
            print(suggestion)

def generate_password():

    while True:
        try:
            length = int(input("\nEnter password length (8-32): "))

            if 8 <= length <= 32:
                break

            print("Password length must be between 8 and 32.")

        except ValueError:
            print("Please enter a valid number.")

    password = []

    # Guarantee one character from each category
    password.append(secrets.choice(string.ascii_uppercase))
    password.append(secrets.choice(string.ascii_lowercase))
    password.append(secrets.choice(string.digits))
    password.append(secrets.choice(string.punctuation))

    characters = (
    "ABCDEFGHJKLMNPQRSTUVWXYZ"
    "abcdefghijkmnopqrstuvwxyz"
    "23456789"
    "!@#$%^&*()-_=+"
)

    # Fill remaining length
    for _ in range(length - 4):
        password.append(secrets.choice(characters))

    # Shuffle the password securely
    secrets.SystemRandom().shuffle(password)

    password = "".join(password)

    print("\nGenerated Strong Password")
    print("-" * 45)
    print(password)

def save_report(password, score, is_common):

    uppercase = sum(1 for c in password if c.isupper())
    lowercase = sum(1 for c in password if c.islower())
    numbers = sum(1 for c in password if c.isdigit())
    special = sum(1 for c in password if c in string.punctuation)

    if score <= 2:
        strength = "Very Weak"
    elif score <= 4:
        strength = "Weak"
    elif score <= 6:
        strength = "Medium"
    else:
        strength = "Strong"

    current_time = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

    with open("report.txt", "w") as file:

        file.write("PASSWORD STRENGTH REPORT\n")
        file.write("=" * 40 + "\n\n")

        file.write(f"Generated On       : {current_time}\n\n")

        file.write(f"Password Length    : {len(password)}\n")
        file.write(f"Uppercase Letters  : {uppercase}\n")
        file.write(f"Lowercase Letters  : {lowercase}\n")
        file.write(f"Numbers            : {numbers}\n")
        file.write(f"Special Symbols    : {special}\n")
        file.write(f"Total Score        : {score}/8\n")
        file.write(f"Password Strength  : {strength}\n")
        file.write(f"Common Password    : {'Yes' if is_common else 'No'}\n")

    print("\n✓ Report saved successfully as 'report.txt'")

def main():

    print("=" * 45)
    print("      PASSWORD STRENGTH CHECKER")
    print("=" * 45)

    print("\n1. Check Password")
    print("2. Generate Strong Password")
    print("3. Exit")

    choice = input("\nEnter your choice (1, 2 or 3): ")

    if choice == "1":

        password = get_password()

        print("\nPassword Analysis")
        print("-" * 45)

        score = 0

        score += check_length(password)
        score += check_uppercase(password)
        score += check_lowercase(password)
        score += check_number(password)
        score += check_special_symbol(password)

        show_strength(password, score)

        is_common = check_common_password(password)

        give_suggestions(password, is_common)
        save_report(password, score, is_common)
    

    elif choice == "2":

        generate_password()

    elif choice == "3":

        print("\n=============================================")
        print("Thank you for using Password Strength Checker!")
        print("Have a great day!")
        print("=============================================")

    else:

        print("\n❌ Invalid Choice!")

if __name__ == "__main__":
    main()
