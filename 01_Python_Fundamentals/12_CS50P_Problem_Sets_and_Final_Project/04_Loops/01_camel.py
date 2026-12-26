# Prompts user for name of variable, displays it in snake_case.
def main():
    name = input("camelCase: ")
    print("snake_case: ", converter(name))


# Takes name, converts it into camelCase to snake_case.
def converter(word: str) -> str:
    if word == word.lower():
        return word
    else:
        for letter in word:
            if letter.isupper():
                new_letter = f"_{letter.lower()}"        
                word = word.replace(letter, new_letter)

        return word

if __name__ == "__main__":
    main()