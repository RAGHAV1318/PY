def main():

    while True:
        a = input("Fraction: ").strip()


        try:
            x,y= a.split("/")

            z = int(x)
            c = int(y)

            if  c==0 or z<0 or c<0 or z>c:
                continue
            pct =  round ((z/c)*100)
        except (ValueError,  ZeroDivisionError):
            
            continue
        else:
            
            break
        

    if pct <=1:
        print("E")
    elif pct >= 99:
        print("F")
    else:
        print(f"{pct}%")







if __name__=="__main__":
    main()

