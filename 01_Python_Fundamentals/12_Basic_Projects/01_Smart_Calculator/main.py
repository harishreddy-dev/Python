def get_inputs():
    """Prompts user for inputs and operation and Returns."""

    choice = get_choice()

    if choice:
        try:
            print("Enter two numbers to perform selected operation.")

            a = int(input("Enter A: "))
            b = int(input("Enter B: "))

        except ValueError:
            print("Sorry! invalid, only integers are allowed. Try again.")

        else:
            return choice, a, b


def get_choice():
    """Prompts user for choice and Return choice."""

    print("Select Required Operation: ")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Divide")

    try:
        choice = int(input("Enter your option: "))

    except ValueError:
        print("Invalid option.")

    else:
        match(choice):
            case 1:
                return "addition"
            case 2:
                return "subtraction"
            case 3:
                return "multiplication"
            case 4:
                return "divide"
            case _:
                print("Invalid select option from given menu.")


def get_result(requirements):
    """Performs operation and Returns result"""

    operation, x, y = requirements

    if operation == "addition":
        return x + y

    elif operation == "subtraction":
        return x - y
    
    elif operation == "multiplication":
        return x * y

    elif operation == "divide":
        try:
            quotient = x / y
        
        except ZeroDivisionError:
            return "undefined"
        
        else:
            return quotient
    

def main():
    """Calls the required functions, gets result and display."""

    print("Calculator Application:")

    try:

        while True:

            requirements = get_inputs()
            if requirements:
                operation, a, b = requirements
                result = get_result(requirements)
            else:
                continue
            
            print(f"The {operation} of {a} and {b}:", result)

            choice = input("Press y to try again: ").lower().strip()

            if choice == "y":
                continue
            else:
                print("Thank you...")
                break

    except KeyboardInterrupt:
        print("Thank you...")

if __name__ == "__main__":
    main()


