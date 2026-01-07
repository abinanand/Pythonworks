
age = int(input("enter your age"))

if age<5:

    print("ticket is free")

elif age in range(5,19):

    print("ticket fare is Rs.10")

elif age in range(19,61):

    print("ticket fare is Rs.20")

else:

    print("ticket fare is Rs.15")