coke=50
while coke >0:
    print("Amount Due: ",coke)
    x = int(input("Insert Coin:"))

    if x in [25,10,5]:
        coke-=x
        

print(f"Change Owed:{abs(coke)}")