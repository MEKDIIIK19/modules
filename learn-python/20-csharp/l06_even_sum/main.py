def parse(text):
    try:
        return int(text)
    except ValueError:
        return None


def main():
    for i in range(2):
        line = input()
        n = parse(line)

        if n is None:
            print("Not a number")
        else:
            print(n * 2)


if __name__ == "__main__":
    main()