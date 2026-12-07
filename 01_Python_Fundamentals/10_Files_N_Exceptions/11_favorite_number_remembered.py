# 10-11. Favorite Number Remembered: Combine the two programs you wrote 
#                                    in Exercise 10-10 into one file. If
#                                    the number is already stored, report
#                                    the favorite number to the user. If
#                                    not, prompt for the user’s favorite
#                                    number and store it in a file. Run
#                                    the program twice to see that it 
#                                    works.


from pathlib import Path
import json


path = Path("fav_number.json")

if path.exists():
    data = path.read_text()
    if data.strip():
        content = json.loads(data)
        print(f"I know your favorite number! It’s {content}.")

    else:
        number = int(input("Enter a Num: "))    
        path.write_text(json.dumps(number))


