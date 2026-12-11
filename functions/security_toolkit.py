# security_toolkit.py
# Provide an interactive security toolkit menu for ports, passwords, and PINs.

MIN_LENGTH = 8


def border(width):
    """Print + followed by width + 2 dashes and +."""
    print("+" + "-" * (width + 2) + "+")


def show_box(text):
    """Display text inside a bordered box."""
    border(len(text))
    print(f"| {text} |")
    border(len(text))


def show_menu():
    """Display the toolkit title and menu options."""
    print("SECURITY TOOLKIT")
    print("1. Check a port")
    print("2. Check a password")
    print("3. PIN guessing time")
    print("q. Quit")


def port_range(port):
    """Return invalid if out of range, else system, user, or dynamic."""
    if port < 0 or port > 65535:
        return "invalid"
    elif port <= 1023:
        return "system"
    elif port <= 49151:
        return "user"
    else:
        return "dynamic"


def check_port():
    """Ask for a port and display its range in a box."""
    port = int(input("Port: "))
    kind = port_range(port)
    show_box(f"Port {port}: {kind}")


def password_problem(password, username):
    """Return the first password policy problem, or an empty string."""
    if len(password) < MIN_LENGTH:
        return f"too short (at least {MIN_LENGTH})"
    if password == username:
        return "same as the username"
    return ""


def check_password():
    """Ask for username and password and display whether accepted or rejected."""
    username = input("Username: ")
    password = input("Password: ")
    problem = password_problem(password, username)
    if problem:
        show_box(f"Rejected: {problem}")
    else:
        show_box("Password accepted")


def days_to_guess(digits, per_second):
    """Return whole days needed to try every PIN."""
    combinations = 10 ** digits
    return combinations // per_second // 86400


def check_pin():
    """Ask for PIN digits and guesses per second and display days in a box."""
    digits = int(input("PIN digits: "))
    per_second = int(input("Guesses per second: "))
    days = days_to_guess(digits, per_second)
    show_box(f"{digits} digits: {days} days")


show_menu()
checks_done = 0

while True:
    choice = input("\nChoice (1, 2, 3, or q): ")
    if choice == "1":
        check_port()
        checks_done += 1
    elif choice == "2":
        check_password()
        checks_done += 1
    elif choice == "3":
        check_pin()
        checks_done += 1
    elif choice == "q":
        break
    else:
        print("Unknown choice.")

show_box(f"Checks done: {checks_done}")
