

num1 = int(input("enter number 1 ="))

num2 = int(input("enter number 2 ="))

operation = input("perform operation, + for add, - for sub, * for multi and / for div")

match operation:
        case"+":
            
            print("addition =",num1+num2)

        case "-":
            
            print("Subtraction =",num1-num2)

        case "*":
          
            print("multiplication =", num1*num2)

        case "/":
            
            print("Division =", num1/num2)

        case _:
          
            print("INVALID")