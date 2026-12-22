a = input("camelCase: ").strip()
for i in a:
    if i.isupper():
        print("_"+i.lower(), end="")

    else:
        print(i,end="")
print()

