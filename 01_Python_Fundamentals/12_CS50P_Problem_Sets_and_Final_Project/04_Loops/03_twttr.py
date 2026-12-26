# Prompts user for text, display text by omitting vowels. 
def main():
    text: str = input("Input: ").strip()
    print("Output:", vowels_remover(text))


# Takes text, removes vowels from text and returns.
def vowels_remover(text: str) -> str:
    vowels = ("a", "e", "i", "o", "u", "A", "E", "I", "O", "U")

    text = list(text)
    for letter in text:
        if letter in vowels:
            text.remove(letter)

    word = ""
    for letter in text:
        word += letter

    return word


if __name__ == "__main__":
    main()