# port_facts.py
# Calculates the number of possible TCP ports and IPv4 addresses using **.
# Sources:
# RFC 9293 (Transmission Control Protocol, Sec. 3.1)
# RFC 791 (Internet Protocol, Sec. 2.3)

PORT_BITS = 16
IPV4_BITS = 32

total_ports = 2 ** PORT_BITS
highest_port = 2 ** PORT_BITS - 1
total_ipv4 = 2 ** IPV4_BITS

print(f"Possible port numbers: {total_ports}")
print(f"Highest port number: {highest_port}")
print(f"Possible IPv4 addresses: {total_ipv4}")
