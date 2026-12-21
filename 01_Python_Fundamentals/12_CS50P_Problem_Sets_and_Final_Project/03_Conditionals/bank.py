# Prompts user for greeting and print amount respectively.
def main():
    greeting = input("Greeting: ").strip().lower()
    print(greeting_validator(greeting))


# Takes greeting and validate it according to given conditions.
def greeting_validator(response):
    if "hello" in response:
        return "$0"
    elif response[0] == "h":
        return "$20"
    else:
        return "$100"


if __name__== "__main__":
    main()
