def parse(text):
    try:
        return int(text)
    except ValueError:
        return None


def main():
    for i in range(2):
        line = input()

        number = parse(line)

        if number is not None:
            print(number * 2)
        else:
            print("Not a number")


if __name__ == "__main__":
    main()