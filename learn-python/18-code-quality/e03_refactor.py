
def convert(n):
    return n * 3 + 1


for n, expected in [(0, 1), (2, 7), (4, 13)]:
    assert convert(n) == expected

print(convert(2))
print(convert(4))
