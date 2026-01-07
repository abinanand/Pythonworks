num1 = int(input("enter number 1 = "))
num2 = int(input("enter number 2 = "))
num3 = int(input("enter number 3 = "))

small_nmum = min(num1,num2,num3)

for i in range(1,small_nmum+1):

    if(num1%1==0 and num2%i==0 and num3%i==0):

        print(i)