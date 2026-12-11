# fix_the_record.py
# This program prints a short record about a network device.

device_name = "edge-router"
# syntax error (cannot start variable name with a number)
second_ip = "192.0.2.1"
# syntax error ('class' is a Python keyword)
device_class = "router"
# runtime error (ValueError: 'twenty-two' cannot be converted to int)
port = int("22")

# runtime error (NameError: 'device_nam' was misspelled)
print("Device:", device_name)
print("Backup IP:", second_ip)
print("Type:", device_class)
print("Port:", port)

# Explanation:
# Python reports the syntax errors first (lines 5 and 6) because Python checks
# the grammar/structure of the entire file before running any line.
# Only after all syntax errors are fixed does the program run and report
# the runtime errors (ValueError on line 7, then NameError on line 8).
