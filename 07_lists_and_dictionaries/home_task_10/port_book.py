# port_book.py
# Look up port numbers in a service dictionary and track known and unknown ports.

SERVICES = {22: "ssh", 25: "smtp", 53: "dns", 80: "http", 443: "https"}


def describe(port):
    """Return the service name for port, or 'unknown'."""
    return SERVICES.get(port, "unknown")


known = []
unknown = []

while True:
    entry = input("Port (or done): ").strip()
    if entry == "done":
        break
    if not entry.isdecimal():
        print("Not a number.")
        continue
    port = int(entry)
    name = describe(port)
    print(f"{port}: {name}")
    if name == "unknown":
        unknown.append(port)
    else:
        known.append(port)

print(f"Known: {len(known)}, Unknown: {len(unknown)}")
print(f"Unknown ports: {sorted(unknown)}")
