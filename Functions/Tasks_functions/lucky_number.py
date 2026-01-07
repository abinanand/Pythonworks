def lucky_number():

    number = int(input("Enter your lucky number (1–100): "))

    if 1 <= number <= 100:

        print("Your lucky number is:", number)

    else:
        
        print("Please enter a number between 1 and 100.")

lucky_number()