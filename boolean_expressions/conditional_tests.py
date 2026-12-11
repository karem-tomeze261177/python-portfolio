# conditional_tests.py
# Evaluates ten conditional tests using comparison and logical operators.

user = "analyst"
role = "viewer"
failed = 3
port = 22

print("Is failed >= 3? I predict True.")
print(failed >= 3)

print("\nIs port == 22? I predict True.")
print(port == 22)

print("\nIs user != 'admin'? I predict True.")
print(user != "admin")

print("\nIs port < 1024? I predict True.")
print(port < 1024)

print("\nIs role == 'viewer' and port == 22? I predict True.")
print(role == "viewer" and port == 22)

print("\nIs failed > 5? I predict False.")
print(failed > 5)

print("\nIs failed <= 2? I predict False.")
print(failed <= 2)

print("\nIs role == 'admin'? I predict False.")
print(role == "admin")

print("\nIs port == 80 or port == 443? I predict False.")
print(port == 80 or port == 443)

print("\nIs not port == 22? I predict False.")
print(not port == 22)
