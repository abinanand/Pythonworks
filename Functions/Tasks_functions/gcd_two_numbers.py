def gcd_two_number(num1,num2):

    gcd=1

    small_num = min(num1,num2)

    for i in range(1,small_num+1):

        if(num1%i==0 and num2%i==0):

         gcd=i

    return gcd

print("gcd of two number =  ",gcd_two_number(12,18))