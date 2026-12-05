# 10-1. Learning Python: Open a blank file in your text editor and write
#                        a few lines summarizing what you’ve learned ab-
#                        -out Python so far. Start each line with the 
#                        phrase In Python you can. . . . Save the file 
#                        as learning_python.txt in the same directory as
#                        your exercises from this chapter. Write a prog-
#                        -ram that reads the file and prints what you 
#                        wrote two times: print the contents once by 
#                        reading in the entire file, and once by storing
#                        the lines in a list and then looping over each 
#                        line.


# the data is in sample.txt
from pathlib import Path

path  = Path("learning_python.txt")

# 1st time:
contents = path.read_text().rstrip()
print(contents,end="")

print("\n")

# 2nd time:
lines = contents.splitlines()

for line in lines:
    print(line)
