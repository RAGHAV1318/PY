def main():
    time=input("What is the time:").strip()
    time_1=convert(time)

    if 7<= time_1 <=8:
        print("Breakfast Time")
    elif 12<= time_1 <=13:
        print("Lunch Time")
    elif 19<= time_1 <=18:
        print("Dinner Time")




def convert(time):
    h,m=time.split(":")
    return float(h) + float(m) /60


if __name__=="__main__":
    main()