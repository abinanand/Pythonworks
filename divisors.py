#number is 8
#1,2,3,,,,,8
#perform pgm for divisors of 8


number=int(input("enter a number"))

i=1

while(i<=number):

    if(number%i==0):

        print(i)

    i+=1