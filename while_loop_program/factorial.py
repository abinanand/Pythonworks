number = int(input("enter a number = "))

factorial = 1
i= 1

while(i<=number):
    factorial=factorial*i
    i+=1

print("the factrial of", number, "is",factorial)