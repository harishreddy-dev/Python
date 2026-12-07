# 10-10. Favorite Number: Write a program that prompts for the user’s 
#                         favorite number. Use json.dumps() to store 
#                         this number in a file. Write a separate program
#                         that reads in this value and prints the message
#                         "I know your favorite number! It’s _____."


from pathlib import Path
import json


def favorite_number():
    number = int(input("Enter a Num: "))

    path = Path("fav_number.json")
    path.write_text(json.dumps(number))


favorite_number()


# 2nd Program to read fav_number.json
# (Note: store this program in another file according to question.)


from pathlib import Path
import json

path = Path("fav_number.json")

content = json.loads(path.read_text())
print(f"I know your favorite number! It’s {content}.")



