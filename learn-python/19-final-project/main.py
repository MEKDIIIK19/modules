
def total(expenses):
    return sum(expenses)


def load(filename):
    try:
        with open(filename, "r") as file:
            return [int(line.strip()) for line in file]
    except FileNotFoundError:
        return []


def save(filename, expenses):
    with open(filename, "w") as file:
        for expense in expenses:
            file.write(str(expense) + "\n")


expenses = load("expenses.txt")

while True:
    choice = input("1 add, 2 total, 0 exit: ")

    if choice == "1":
        cents = int(input("Cents: "))
        expenses.append(cents)
        save("expenses.txt", expenses)

    elif choice == "2":
        print(total(expenses))

    elif choice == "0":
        break
