# 10-8. Cats and Dogs: Make two files, cats.txt and dogs.txt. Store at 
#                      least three names of cats in the first file and 
#                      three names of dogs in the second file. Write a 
#                      program that tries to read these files and print 
#                      the contents of the file to the screen. Wrap your
#                      code in a try-except block to catch the 
#                      FileNotFound error, and print a friendly message 
#                      if a file is missing. Move one of the files to a 
#                      different location on your system, and make sure 
#                      the code in the except block executes properly.


from pathlib import Path


cats = Path("cats.txt")
dogs = Path("dogs.txt")

try:
    cats_info = cats.read_text()
    dogs_info = dogs.read_text()

except FileNotFoundError:
    print("The file is missing.")

else:
    print("The cats names:")
    print(cats_info)
    print("\n",end="")
    print("The dogs names:")
    print(dogs_info)