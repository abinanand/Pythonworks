
weight_in_kg = int(input("Enter weight in kg"))

height_in_cm = int(input("Enter height in cm"))

height_in_m = height_in_cm/100

BMI = weight_in_kg/(height_in_m**2)

BMI = round(BMI,0)

if BMI in range(0,20):

    print("UNDER WEIGHT")

elif BMI in range(20,25):

    print("NORMAL")

elif BMI in range(25,30):

    print("OVER-WEIGHT")

else:

    print("OBESE")