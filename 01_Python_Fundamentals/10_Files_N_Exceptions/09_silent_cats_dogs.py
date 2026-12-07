# 10-9. Silent Cats and Dogs: Modify your except block in Exercise 10-7 
#                             to fail silently if either file is missing.


from pathlib import Path


cats = Path("cats.txt")
dogs = Path("dogs.txt")

try:
    cats_info = cats.read_text()
    dogs_info = dogs.read_text()

except FileNotFoundError:
    pass

else:
    print("The cats names:")
    print(cats_info)
    print("\n",end="")
    print("The dogs names:")
    print(dogs_info)