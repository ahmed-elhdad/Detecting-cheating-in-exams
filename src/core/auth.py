import getpass

USERS = {
    "admin": "admin123",
    "student": "student123",
}


def authenticate(username: str, password: str) -> bool:
    """Return True if the provided credentials match a known user."""
    return USERS.get(username) == password


def login_prompt(max_attempts: int = 3) -> bool:
    """Prompt the user to log in before opening the camera."""
    print("=== Exam Proctor Login ===")
    for attempt in range(1, max_attempts + 1):
        username = input("Username: ").strip()
        password = getpass.getpass("Password: ")

        if authenticate(username, password):
            print(f"Login successful. Welcome, {username}!")
            return True

        print(f"Login failed ({attempt}/{max_attempts}).")

    print("Too many failed login attempts. Exiting.")
    return False
