

principle_amount = int(input("enter the princple amount"))
rate_of_interest = int(input("enter the rate of interest"))
Number_of_months = int(input("enter the number of months"))

rate_of_interest_monthly = rate_of_interest/(12*100)
EMI_amount = (principle_amount*rate_of_interest_monthly*(1+rate_of_interest_monthly)**Number_of_months)/(((1+rate_of_interest_monthly)**Number_of_months)-1)

print(EMI_amount)