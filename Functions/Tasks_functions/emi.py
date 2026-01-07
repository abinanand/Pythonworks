def emi(loan_amount,tenure,interest):

    interest_monthly = interest/(12*100)
                                                            # EMI formula: [P * R * (1+R)^N] / [(1+R)^N - 1]
    months = tenure*12

    emi_amount= (loan_amount*interest_monthly*(1+interest_monthly)**months)/((1+interest_monthly)**months-1)

    return round(emi_amount)

print("per_month_emi = ", emi(560000,3,9))