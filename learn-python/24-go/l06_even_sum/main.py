
def parse(text):
    try:
        return int(text)
    except ValueError:
        return None


for _ in range(2):
    line = input()
    n = parse(line)

    if n is None:
        print("Not a number")
    else:
        print(n * 2)
