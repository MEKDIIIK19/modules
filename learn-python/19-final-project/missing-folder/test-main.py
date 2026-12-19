def amount(text):
    try:
        value = int(text)
    except ValueError:
        return None
    return value if value > 0 else None


def total(expenses):
    return sum(expenses)


def save_expenses(expenses, path):
    with open(path, "w") as file:
        for value in expenses:
            file.write(str(value) + "\n")


def load_expenses(path):
    try:
        with open(path, "r") as file:
            return [int(line.strip()) for line in file]
    except FileNotFoundError:
        return []


def main():
    assert amount("abc") is None
    assert amount("0") is None
    assert amount("-5") is None
    assert amount("250") == 250
    assert total([100, 250]) == 350

    save_expenses([100, 250], "test_expenses.txt")
    assert load_expenses("test_expenses.txt") == [100, 250]

    print("OK")


if __name__ == "__main__":
    main()