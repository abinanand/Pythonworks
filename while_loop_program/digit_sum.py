
number = int(input("enter the number")) #567

sum=0 #18

while(number!=0): #567!=0 , 56!=0 , 5!=0

    digit = number%10 #567%10=7 , 56%10=6 , 5%10=5

    sum = sum+digit # 0+7, 7+6 , 7+6+5

    number = number//10 #567//10=56, 56//10=5 , 5//0=0

print(sum)