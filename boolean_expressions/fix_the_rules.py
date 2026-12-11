# fix_the_rules.py
# This program checks a connection against three rules.

role = input("Role: ")
# runtime error (input() returns a str, causing TypeError when comparing with 1023)
port = int(input("Port: "))

# syntax error (= is assignment, == is needed for comparison)
is_admin = role == "admin"
# syntax error (=< is not a valid operator in Python, <= is required)
is_system_port = port <= 1023
# semantic error (443 alone is always True; need full comparison port == 443)
is_web_port = port == 80 or port == 443

print(f"Admin: {is_admin}")
print(f"System port: {is_system_port}")
print(f"Web port: {is_web_port}")
