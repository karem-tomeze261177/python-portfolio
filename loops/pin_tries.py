# pin_tries.py
# Allows up to 3 attempts to enter the correct PIN.

MAX_TRIES = 3
CORRECT_PIN = "2580"

tries = 0
granted = False

while tries < MAX_TRIES:
    pin = input("PIN: ")
    tries += 1
    if pin == CORRECT_PIN:
        print("Access granted.")
        granted = True
        break
    else:
        print(f"Wrong PIN. Tries left: {MAX_TRIES - tries}")

if not granted:
    print("Card blocked.")
