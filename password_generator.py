import random
import string

def generate_password(length):
    """Generate a random password of a given length."""
    if length < 4:
        print("Password length should be at least 4 to include all character types.")
        return None

    # Define character sets
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    numbers = string.digits
    symbols = string.punctuation

    # Ensure the password has at least one of each character type
    password_list = [
        random.choice(lower),
        random.choice(upper),
        random.choice(numbers),
        random.choice(symbols)
    ]

    # Fill the rest of the password length with a mix of all characters
    all_chars = lower + upper + numbers + symbols
    password_list += [random.choice(all_chars) for _ in range(length - 4)]

    # Shuffle the list to ensure randomness and join to form the password string
    random.shuffle(password_list)
    return "".join(password_list)

def main():
    """Main function to run the password generator."""
    try:
        length = int(input("Enter the desired length for the password: "))
        password = generate_password(length)
        if password:
            print(f"Generated Password: {password}")
    except ValueError:
        print("Invalid input. Please enter a number for the length.")

if __name__ == "__main__":
    main()
