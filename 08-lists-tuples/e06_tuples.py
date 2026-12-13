a = (1, 2)

b = list(a)
b[0] = 5
a = tuple(b)

print(a)