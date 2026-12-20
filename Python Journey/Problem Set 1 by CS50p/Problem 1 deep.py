def main():

    n   =  input("What is the answer to the greatest question of life, the universe, and everything? ").lower().strip()

    if n in {"42" , "forty two" , "forty-two"}:
        print("Yes")

    else:
        print("No")


main()