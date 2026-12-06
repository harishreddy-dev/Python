# 10-5. Guest Book: Write a while loop that prompts users for their name.
#                   Collect all the names that are entered, and then 
#                   write these names to a file called guest_book.txt. 
#                   Make sure each entry appears on a new line in the file.


from pathlib import Path


path = Path("guest_book.txt")

guest_names = ""
while True:
    guest = input("Enter your name: ").title()
    if guest: 
        guest_names += f"{guest}\n"
    else:
        break


path.write_text(guest_names)

# prints guest list.

print("The Guest Names list:")
print(path.read_text())
