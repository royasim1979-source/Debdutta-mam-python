year = int(input("Enter the year:"))
if (year%4 == 0):
    if (year%400 ==0):
        print(year," is a leap year. ")
    elif (year%4==0 and year%100!=0):
        print(year," is a leap year. ")
    elif (year%400!= 0):
        print(year," is not a leap year. ")
    else:
        pass
else:
    print(year," is not a leap year. ")
