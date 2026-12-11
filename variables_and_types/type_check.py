# type_check.py
# Predicts and checks data types, and converts between str, int, and float.

# Predictions:
# 8080 -> <class 'int'>
# "8080" -> <class 'str'>
# 99.5 -> <class 'float'>
# "198.51.100.7" -> <class 'str'>
# 1_000 -> <class 'int'>

print(type(8080))
print(type("8080"))
print(type(99.5))
print(type("198.51.100.7"))
print(type(1_000))

print(int("443"), type(int("443")))
print(str(8080), type(str(8080)))
print(float("2.5"), type(float("2.5")))
