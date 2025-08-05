import string as st  # Import string module for character sets
import random as rm  # Import random module for random choices

def generate_password(password_length, include_letters, include_numbers, include_symbols):
    """
    Generates a random password based on user preferences.
    Ensures at least one character from each selected type is included.
    """
    password_list = []  # List to hold password characters
    all_characters = ''  # String to hold all possible characters

    # Add letters if selected
    if include_letters:
        all_characters += st.ascii_letters  # Add all letters to possible characters
        password_list.append(rm.choice(st.ascii_letters))  # Ensure at least one letter

    # Add numbers if selected
    if include_numbers:
        all_characters += st.digits  # Add digits to possible characters
        password_list.append(rm.choice(st.digits))  # Ensure at least one digit

    # Add symbols if selected
    if include_symbols:
        all_characters += st.punctuation  # Add punctuation to possible characters
        password_list.append(rm.choice(st.punctuation))  # Ensure at least one symbol

    remaining_length = password_length - len(password_list)  # Calculate remaining length

    # Add random characters to fill the rest of the password
    for _ in range(remaining_length):
        password_list.append(rm.choice(all_characters))

    rm.shuffle(password_list)  # Shuffle to randomize character positions

    return "".join(password_list)  # Return the password as a string

def main():
    """
    Main function to interact with the user and generate passwords.
    """
    while True:
        try:
            # Get password length from user
            password_length = int(input("Enter the desired length of the password: "))
            if password_length < 1:
                print("The password must have at leats 1 character")
                continue

            # Get user preferences for character types
            include_letters = input("Include letters? (y/n): ").lower() == 'y'
            include_numbers = input("Include numbers? (y/n): ").lower() == 'y'
            include_symbols = input("Include symbols? (y/n): ").lower() == 'y'

            # Ensure at least one type is selected
            if not (include_letters or include_numbers or include_symbols):
                print("You must select at least 1 type of symbol")
                continue

            # Generate and display the password
            print(f"Generated password: {generate_password(password_length, include_letters, include_numbers, include_symbols)} \n")

        except ValueError:
            print("Error in the value: Please enter a valid value")

        # Ask if the user wants to generate another password
        again = input("Do you want to generate a password again? (y/n): ").lower()
        if again != 'y':
            break

    print("Thank you for using the password generator\n")

if __name__ == "__main__":
    main()  # Run the main function if the script is executed
