def is_adult(age):
    return age >= 18
assert is_adult(18) is True, "threshold"
assert is_adult(17) is False, "below threshold"
print("OK")