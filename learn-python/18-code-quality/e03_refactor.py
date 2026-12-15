
def convert(number):
    multiplier = 3
    offset = 1
    return number * multiplier + offset


test_cases = [
    (0, 1),
    (2, 7),
    (4, 13),
]

for number, expected in test_cases:
    assert convert(number) == expected

print(convert(2))
print(convert(4))
