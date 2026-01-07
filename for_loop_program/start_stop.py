#read start and stop
#display all numbers from start to stop


start = int(input("enter start ="))

stop = int(input("enter stop = "))

if start<stop:

    for num in range(start,stop+1):
        print(num)

else:

    for num in range(start,stop,-1):
        print(num)


