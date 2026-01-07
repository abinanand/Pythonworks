
db_password = "AB@1997"
db_otp = 5687

password = input("Enter the password")
otp = int(input("enter the otp"))

if db_password==password:
    
    print("enter the otp")

    if otp==db_otp:

        print("LOGIN SUCCESSFUL")

    else:

        print("Incorrect OTP")

else:

    print("Incorrect password")