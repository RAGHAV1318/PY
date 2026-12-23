def main():
    plates = input("Plate: ").strip()
    if is_valid(plates):
        print("Valid")
    else:
        print("Invalid")


def is_valid(plates):
    if not (2 <= len(plates) <= 6):
        return False
    if not plates[0:2].isalpha():
        return False
    if not plates.isalnum():
        return False

    for i in range(len(plates)):
        if plates[i].isdigit():
            if plates[i] == "0":
                return False
            return plates[i:].isdigit()

    return True


if __name__ == "__main__":
    main()
