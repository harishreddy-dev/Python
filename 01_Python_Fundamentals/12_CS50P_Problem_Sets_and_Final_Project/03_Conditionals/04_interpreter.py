# Prompts user for expression, display the result.
def main():
    expression = input("Expression: ").split(" ")
    x = int(expression[0])
    y = expression[1]
    z = int(expression[2])
    print(interpreter(x, y, z))


# Takes operands and operator and returns result in float-point upto 1 decimal.
def interpreter(x, y, z):

    match y:
        case "+":
            result = x + z
            return f"{result:.1f}"

        case "-":
            result = x - z
            return f"{result:.1f}"

        case "*":
            result = x * z
            return f"{result:.1f}"

        case "/":
            result = x / z
            return f"{result:.1f}"

        case "%":
            result = x % z
            return f"{result:.1f}"


if __name__ == "__main__":
    main()