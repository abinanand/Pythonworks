def is_perfect_number(number):
    flag= True
    sum=0
    for i in range(1,number):
        if number%i==0:
            sum+=i

    print(sum==number)

is_perfect_number(6)
is_perfect_number(22)

    

    

        

        

