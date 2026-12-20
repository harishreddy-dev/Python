# Take input from User.
def main():
    msg = input()
    result = convert(msg)
    print(result)


# convert function to convert symbols into emoji.
def convert(text):
    text = text.replace(":)","🙂").replace(":(","🙁")
    return text


main()
