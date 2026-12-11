# ip_counter.py
# Count occurrences of IP addresses and identify the most frequent IP.


def count_ips(ips):
    """Return a dictionary mapping each IP to how many times it appears."""
    counts = {}
    for ip in ips:
        counts[ip] = counts.get(ip, 0) + 1
    return counts


def most_frequent(counts):
    """Return a tuple (ip, count) with the largest count in sorted key order."""
    best_ip = ""
    best_count = 0
    for ip in sorted(counts):
        if counts[ip] > best_count:
            best_ip = ip
            best_count = counts[ip]
    return best_ip, best_count


line = input("IP addresses: ")
ips = line.split()

if len(ips) == 0:
    print("No addresses.")
else:
    counts = count_ips(ips)
    print(f"Total: {len(ips)}")
    print(f"Unique: {len(counts)}")
    for ip in sorted(counts):
        print(f"{ip}: {counts[ip]}")
    top_ip, top_count = most_frequent(counts)
    print(f"Most frequent: {top_ip} ({top_count})")
