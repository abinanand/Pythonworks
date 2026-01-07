#fizzbuzz from 1 to 20

i=1

while(i<=20):

    if(i%3==0):

        print("Fizz")

    elif(i%5==0):

        print("Buzz")
    elif(i%3==0 and i%5==0):

        print("FizzBuzz")

    else:

        print(i)

    i+=1