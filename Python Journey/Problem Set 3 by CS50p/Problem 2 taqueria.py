def main():
    a ={"Baja Taco": 4.25, "Burrito": 7.50,
        "Quesadilla": 8.50, "Nachos": 11.00,
        "Super Burrito": 8.50, "Super Quesadilla": 9.50,
        "Taco": 3.00, "Tortilla Salad": 8.00, "Bowl":8.50}
    total =0
    while True:
        try:
            i= input("Item: ").strip().title()
            print(a[i])
        except EOFError:
            break
        if i in a:
            total+= a[i]
            print(f"Total: {total:.2f}")

        

if __name__=="__main__":   
    main()