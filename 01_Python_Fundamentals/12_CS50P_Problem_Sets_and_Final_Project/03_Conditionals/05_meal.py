# Prompts user for time, verifies time and displays meal time.
def main():
    time = input("What's time is it? ").strip()

    meal_time = convert(time)

    if 7 <= meal_time <= 8:
        print("breakfast time")
    elif 12 <= meal_time <= 13:
        print("lunch time")
    elif 18 <= meal_time <= 19:
        print("dinner time")
    else:
        exit()


# Takes time converts, returns time in floating point.
def convert(time):
    time = time.split(":")

    hour = int(time[0])
    minute = int(time[1])

    total_time = hour * 60 + minute
    total_time = total_time / 60

    return round(total_time, 2)


if __name__ == "__main__":
    main()
