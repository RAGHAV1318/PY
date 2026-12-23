def main():
    items={}
    while True:
        try:
            i= input("Item: ").strip().upper()
        except EOFError:
            break
        if not items:
            continue
    items[i]=items.get(item,0)+1

    for i in sorted(items):
        print(f"{items[i]} {i}")
main()