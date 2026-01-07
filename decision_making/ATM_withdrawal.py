

db_ATM_pin = 1234
balance = 25000

ATM_pin = int(input("enter the ATM pin"))

if db_ATM_pin==ATM_pin:
    
    amount =int(input("enter the amount"))

    if amount<=balance:

        print("Withdrawal Succesful")

    else:

        print("Insufficient balance")

else:

    print("Incorrect Pin")
    

