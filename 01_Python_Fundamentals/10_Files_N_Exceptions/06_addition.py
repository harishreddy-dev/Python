# 10-6. Addition: One common problem when prompting for numerical input 
#                 occurs when people provide text instead of numbers. 
#                 When you try to convert the input to an int, you’ll 
#                 get a ValueError. Write a program that prompts for two
#                 numbers. Add them together and print the result. Catch
#                 the ValueError if either input value is not a number, 
#                 and print a friendly error message. Test your program 
#                 by entering two numbers and then by entering some text
#                 instead of a number.



def main():
    """Takes two values and prints the result with ValueError exception handling."""

    try:
        a = int(input("What's A: "))
        b = int(input("What's B: "))

    except ValueError:
        print("Sorry! Please enter valid integer values.")

    else:
        print("The sum of A and B:", a + b)


if __name__ == "__main__":
    main()