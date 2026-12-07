# 10-7. Addition Calculator: Wrap your code from Exercise 10-5 in a while
#                            loop so the user can continue entering num-
#                            -bers, even if they make a mistake and enter
#                            text instead of a number.


while True:

    try:
        a = int(input("What's A: "))
        b = int(input("What's B: "))

    except ValueError:
        print("Sorry! Please enter valid integer values.")

    else:
        print("The sum of A and B:", a + b)