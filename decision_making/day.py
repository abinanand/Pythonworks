
day= int(input("enter the day from 1 to 7"))

if day in range (1,6):

    print("WEEKDAY")

elif day in range (6,8):

    print("WEEKEND")

else:

    print("Invalid Day")