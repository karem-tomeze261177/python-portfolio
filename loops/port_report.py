# port_report.py
# Classifies a range of ports using IANA categories and counts ports checked.

start_port = int(input("Start port: "))
end_port = int(input("End port: "))

count = 0
for port in range(start_port, end_port + 1):
    count += 1
    if port <= 1023:
        print(f"{port}: system")
    elif port <= 49151:
        print(f"{port}: user")
    else:
        print(f"{port}: dynamic")

print(f"Ports checked: {count}")
