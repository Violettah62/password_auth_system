import hashlib
import re


# ==============================
# Password Security Class
# ==============================
class PasswordSecurity:
    """
    Handles password hashing and strength validation
    Demonstrates:
    - Password hashing
    - Input validation
    """

    def hash_password(self, password):
        """
        Hash password using SHA-256
        Secure storage: never store plain text passwords
        """
        return hashlib.sha256(password.encode()).hexdigest()

    def check_strength(self, password):
        """
        Check password strength based on:
        - Length ≥ 8
        - Uppercase
        - Lowercase
        - Number
        """

        if len(password) < 8:
            print("❌ Password must be at least 8 characters long")
            return False

        if not re.search(r"[A-Z]", password):
            print("❌ Must contain at least one uppercase letter")
            return False

        if not re.search(r"[a-z]", password):
            print("❌ Must contain at least one lowercase letter")
            return False

        if not re.search(r"[0-9]", password):
            print("❌ Must contain at least one number")
            return False

        print("✅ Strong password")
        return True


# ==============================
# User Class
# ==============================
class User:
    """
    Represents a system user
    Demonstrates:
    - Secure storage (hashed password only)
    """

    def __init__(self, username, hashed_password):
        self.username = username
        self.hashed_password = hashed_password


# ==============================
# Authentication System Class
# ==============================
class AuthenticationSystem:
    """
    Handles login and access control
    Demonstrates:
    - Authentication logic
    - Access control
    """

    def __init__(self):
        self.users = {}  # username -> User object

    def register(self, username, password, security):
        """
        Register a new user after validating password strength
        """

        if username in self.users:
            print("❌ Username already exists")
            return

        if security.check_strength(password):
            hashed = security.hash_password(password)
            user = User(username, hashed)
            self.users[username] = user
            print("✅ User registered successfully")

    def login(self, username, password, security):
        """
        Authenticate user by comparing hashed passwords
        """

        if username not in self.users:
            print("❌ User not found")
            return False

        user = self.users[username]
        hashed_input = security.hash_password(password)

        if hashed_input == user.hashed_password:
            print("✅ Login successful")
            return True
        else:
            print("❌ Incorrect password")
            return False


# ==============================
# MAIN PROGRAM
# ==============================
def main():
    security = PasswordSecurity()
    auth_system = AuthenticationSystem()

    while True:
        print("\n==== AUTH SYSTEM ====")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            username = input("Enter username: ")
            password = input("Enter password: ")
            auth_system.register(username, password, security)

        elif choice == "2":
            username = input("Enter username: ")
            password = input("Enter password: ")
            auth_system.login(username, password, security)

        elif choice == "3":
            print("Exiting system...")
            break

        else:
            print("❌ Invalid option")


# Run program
if __name__ == "__main__":
    main()
