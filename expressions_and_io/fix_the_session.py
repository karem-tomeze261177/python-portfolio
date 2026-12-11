# fix_the_session.py
# This program reports a user's session time.

username = input("Username: ")
# runtime error (input() returns a str, causing TypeError in math operations below)
total_seconds = int(input("Session length in seconds: "))

# semantic error (/ gives a float like 15.083..., // is needed for whole minutes)
minutes = total_seconds // 60
seconds = total_seconds % 60

print("=" * 30)
# semantic error (missing 'f' before quotes, so {username} was printed as plain text)
print(f"User: {username}")
# runtime error (cannot concatenate str and int 'minutes' without str())
print("Session: " + str(minutes) + " min " + str(seconds) + " s")
print("=" * 30)
