
try:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    print("Addition:", a + b)
    print("Subtraction:", a - b)
    print("Multiplication:", a * b)

    if b == 0:
        print("Error: Cannot divide by zero.")
    else:
        print("Division:", a / b)

except ValueError:
    print("Error: Please enter valid numbers.")
