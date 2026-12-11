# fix_the_policy.py
# Check a new password against an example policy and classify its length.

MIN_LENGTH = 12

username = input("Username: ")
password = input("New password: ")

# syntax error (missing colon ':' at the end of the if header)
if len(password) < MIN_LENGTH:
    print("- Too short.")
# semantic error (elif stops after the first True test; separate if reports all broken rules)
if password == username:
    print("- Same as the username.")

# semantic error (wrong order: >= 16 must come before >= MIN_LENGTH so long passwords match first)
if len(password) >= 16:
    strength = "long"
elif len(password) >= MIN_LENGTH:
    strength = "acceptable"
else:
    strength = "short"

# semantic error (indented inside else, so it only printed for short passwords; must be unindented)
print(f"Length: {len(password)} ({strength})")
