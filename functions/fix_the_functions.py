# fix_the_functions.py


def print_header():
    """Display the report header."""
    print("=" * 30)
    print("LOGIN REPORT")
    print("=" * 30)


# runtime error (print_header was called before its def line, causing NameError)
print_header()


def lock_minutes(failed, minutes=15):
    """Return failed * minutes if failed >= 3, else 0."""
    if failed >= 3:
        # semantic error (computed total without returning it, so function always returned 0)
        return failed * minutes
    return 0


def login_line(username, failed):
    """Return one line of the report."""
    minutes = lock_minutes(failed)
    return f"{username}: {failed} failed, locked {minutes} min"


# runtime error (unexpected keyword argument 'user', parameter name is 'username')
print(login_line(username="sara", failed=4))
# semantic error (fruitful function return value was not printed)
print(login_line("omar", 1))
