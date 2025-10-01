import re

# Regular expression pattern for a valid email address
EMAIL_REGEX = r"^[a-zA-Z0-9]+@[a-zA-Z]+\.[a-zA-Z]+$"

def is_valid_email(email):
    return re.match(EMAIL_REGEX, email)

def login():
    email = input("Enter your email: ")

    if not is_valid_email(email):
        print("Invalid email format....\u274C")
        return

    print(" Email format is valid....\u2705")

      # Run the login script
if __name__ == "__main__":
    login()   #function runs only when the script is executed directly
    