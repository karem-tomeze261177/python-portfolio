# username_policy.py
# Clean a username and check it against length and character rules.

MIN_LENGTH = 3
MAX_LENGTH = 12


def clean(username):
    """Return username stripped of whitespace and in lowercase."""
    return username.strip().lower()


def bad_character(username):
    """Return the first disallowed character, or an empty string."""
    for ch in username:
        if not (ch.isalnum() or ch == "_"):
            return ch
    return ""


def policy_problem(username):
    """Return the first username policy problem, or an empty string."""
    if len(username) < MIN_LENGTH or len(username) > MAX_LENGTH:
        return f"length must be {MIN_LENGTH} to {MAX_LENGTH}."
    if not username[0].isalpha():
        return "it must start with a letter."
    bad = bad_character(username)
    if bad != "":
        return f"the character {bad} is not allowed."
    return ""


raw_username = input("New username: ")
username = clean(raw_username)
problem = policy_problem(username)

if problem == "":
    print(f"Accepted [{username}].")
else:
    print(f"Rejected [{username}]: {problem}")
