import re
import hashlib

# Function to check password strength
def is_strong_password(password):
    if len(password) < 8:
        return False

    if not re.search(r"[A-Z]", password):
        return False

    if not re.search(r"[a-z]", password):
        return False

    if not re.search(r"[0-9]", password):
        return False

    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False

    return True


# Function to hash password
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


# Registration
print("=== Register ===")
while True:
    password = input("Create a strong password: ")

    if is_strong_password(password):
        confirm_password = input("Confirm password: ")
        if password == confirm_password:
            stored_password = hash_password(password)
            print("Registration successful!\n")
            break
        else:
            print("Passwords do not match. Try again.\n")
    else:
        print("Password must contain:")
        print("- At least 8 characters")
        print("- One uppercase letter")
        print("- One lowercase letter")
        print("- One number")
        print("- One special character\n")


# Login system
print("=== Login ===")
attempts = 3

while attempts > 0:
    login_password = input("Enter your password: ")

    if hash_password(login_password) == stored_password:
        print("Login successful! Access granted.")
        break
    else:
        attempts -= 1
        print(f"Incorrect password. Attempts left: {attempts}")

if attempts == 0:
    print("Too many failed attempts. Access denied.")