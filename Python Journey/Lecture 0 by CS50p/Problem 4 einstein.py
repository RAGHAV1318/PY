SPEED_OF_LIGHT = 300000000


def main():
    mass = int(input("m: "))
    energy = mass * (SPEED_OF_LIGHT ** 2)
    print(energy)


if __name__ == "__main__":
    main()