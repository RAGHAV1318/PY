months = [ "January",
            "February",
            "March",
            "April",
            "May",
            "June",
            "July",
            "August",
            "September",
            "October",
            "November",
            "December",
]

def main():
    while True:
        date=input("Date: ").strip()
        try:
            if "/" in date:
                month, day, year = date.split("/")
                month = int(month)
                day = int(day)
                year = int(year)

            elif "," in date:
                month_2,year_2 = date.split(",")
                month_3,dat_2=month_2.strip().split(" ")
                month=months.index(month_3.strip())+1
                day = int(dat_2)
                year = int(year_2.strip())
            else:
                continue

        except (ValueError, IndexError):
            continue    
        if 1<= month <=12 and 1<= day <=31:
            print(f"{year:04}-{month:02}-{day:02}")
            break

if __name__=="__main__":
    main()
         