# int_research.py
# Researches and tests which string formats int() can convert.

# Predictions:
# 1. int(" 22 ") -> Works (22). Leading and trailing whitespace is ignored by int().
# 2. int("+22") -> Works (22). A leading '+' or '-' sign is allowed before digits.
# 3. int("0022") -> Works (22). Leading zeros are allowed in base 10 string conversion.
# 4. int("2_2") -> Works (22). Single underscores between digits are allowed for readability.

print(int(" 22 "))
print(int("+22"))
print(int("0022"))
print(int("2_2"))

# Source: https://python.org
