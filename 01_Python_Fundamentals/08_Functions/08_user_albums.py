# 8-8. User Albums: Start with your program from Exercise 8-7. Write a 
#                   while loop that allows users to enter an album’s artist
#                   and title. Once you have that information, call 
#                   make_album() with the user’s input and print the 
#                   dictionary that’s created. Be sure to include a quit
#                   value in the while loop.


def make_album(artist, title):
    """Builds and returns a dictionary describing a music album."""

    album =  {"Artist" : artist, "Title" : title}
    return album

def main():
    """Prompts the user to enter album information and prints the album dictionary."""

    while True:
        
        artist_name = input("Enter the Artist name: ")
        if artist_name == 'quit':
            break

        album_title = input("Enter the Album name: ")
        print(make_album(artist_name, album_title))

if __name__ == "__main__":
    main()