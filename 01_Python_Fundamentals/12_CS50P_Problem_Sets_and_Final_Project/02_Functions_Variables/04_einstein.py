# Take input(mass) from user.
def main():
    mass=int(input("m: "))
    energy=total_energy(mass)
    print(energy)


# Function to calculate the total energy.
def total_energy(weight):
    c = 300000000
    weight = weight * pow(c, 2)
    return weight


main()
