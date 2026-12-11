# truth_research.py
# Researches and tests truth value testing on different values.

# Predictions:
# 1. bool("") -> False, because empty strings count as False.
# 2. bool("0") -> True, because it is a non-empty string (contains one character).
# 3. bool(0) -> False, because zero of any numeric type counts as False.
# 4. bool(0.0) -> False, because zero of any numeric type (including float 0.0) counts as False.
# 5. bool("False") -> True, because it is a non-empty string, even though the text says False.

print(bool(""))
print(bool("0"))
print(bool(0))
print(bool(0.0))
print(bool("False"))

# Source: https://python.org
