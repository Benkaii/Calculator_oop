from app.operations import Operations


def calculator():
    print("Welcome to the Calculator App!")
    print("Enter 'q' at any time to quit.\n")

    while True:
        operation = input(
            "Choose an operation (+, -, *, /): "
        ).strip()

        if operation.lower() == "q":
            print("Goodbye!")
            break

        if operation not in ["+", "-", "*", "/"]:
            print("Invalid operation. Please try again.\n")
            continue

        first_number = input("Enter the first number: ").strip()

        if first_number.lower() == "q":
            print("Goodbye!")
            break

        second_number = input("Enter the second number: ").strip()

        if second_number.lower() == "q":
            print("Goodbye!")
            break

        try:
            num1 = float(first_number)
            num2 = float(second_number)

            if operation == "+":
                result = Operations.add(num1, num2)

            elif operation == "-":
                result = Operations.subtract(num1, num2)

            elif operation == "*":
                result = Operations.multiply(num1, num2)

            else:
                result = Operations.divide(num1, num2)

            print(f"Result: {result}\n")

        except ValueError as error:
            print(f"Error: {error}\n")
