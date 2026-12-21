# Prompts user response and prints answer.
def main():
    response = input("What is the Answer to the Great Question of Life, the Universe, and Everything? ").lower().strip()
    print(answer(response))


# Takes response and return answer.
def answer(res):
    if res == '42':
        return "Yes"
    elif res == 'forty-two':
        return "Yes"
    elif res == 'forty two':
        return "Yes"
    else:
        return "No"


if __name__ == '__main__':
    main()
