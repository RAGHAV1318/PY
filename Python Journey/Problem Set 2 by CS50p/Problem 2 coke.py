coke=50
while coke >0:
    print("Amount due: ",coke)
    x = int(input("Inert Coin:"))

    if x in [25,10,5]:
        coke-=x
        

print(f"Change Owned:{abs(coke)}")