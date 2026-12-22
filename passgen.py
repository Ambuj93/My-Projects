import random
import string

def generate_password(length):
    # Combine letters, digits, and punctuation
    characters = string.ascii_letters + string.digits + string.punctuation
    # Randomly pick characters for the chosen length
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def check_strength(password):
    has_upper = any(char.isupper() for char in password)
    has_lower = any(char.islower() for char in password)
    has_digit = any(char.isdigit() for char in password)
    has_special = any(char in string.punctuation for char in password)

    score = sum([has_upper, has_lower, has_digit, has_special])

    if len(password) >= 12 and score == 4:
        return "Strong "
    elif len(password) >= 8 and score >= 3:
        return "Medium "
    else:
        return "Weak (Use 12+ chars with uppercase, numbers & symbols)"

# Main menu loop
while True:
    print("\n--- Password Generator & Checker ---")
    print("1. Generate a new password")
    print("2. Check password strength")
    print("3. Exit")
    
    choice = input("Choose an option (1/2/3): ")

    if choice == '1':
        try:
            length = int(input("Enter desired password length (e.g., 12): "))
            if length < 4:
                print("Please choose a length of at least 4.")
            else:
                new_pass = generate_password(length)
                print(f"Generated Password: {new_pass}")
                print(f"Strength: {check_strength(new_pass)}")
        except ValueError:
            print("Invalid input! Please enter a number.")

    elif choice == '2':
        user_pass = input("Enter a password to check: ")
        print(f"Strength: {check_strength(user_pass)}")

    elif choice == '3':
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")