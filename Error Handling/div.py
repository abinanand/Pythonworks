num1 = int(input("Enter number 1 = "))
num2 = int (input("Enter number 2 = "))

try:

    result = num1/num2
    print(result)
except Exception as e:

    num2 = int(input("Enter another number = "))

    result = num1/num2

    print(result)

finally:

    print("Sending text message...")

    print("Sending Email....")