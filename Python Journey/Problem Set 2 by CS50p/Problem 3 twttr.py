a=input("Input: ").strip()
vowels=["a","e","i","o","u"]

for i in a:
    if i.lower() not in vowels:
        print(i,end="")

print()