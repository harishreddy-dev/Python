# 10-4. Guest: Write a program that prompts the user for their name.
#              When they respond, write their name to a file called 
#              guest.txt.


from pathlib import Path


guest = input("Enter your name: ").title()

if guest:
    path = Path("guest.txt")

    path.write_text(guest)

    # to see guest name.
    print("Guest: " + path.read_text())
