denominations = (25, 10, 5)
amount = 50

while True:
    print("Amount Due:", amount)
    coin: int = int(input("Insert Coin: "))

    if amount >= 0:
        if coin in denominations:
            amount = amount - coin

    if amount <= 0:
        print("Change Owed:", abs(amount))
        break
