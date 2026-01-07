def bmi(height_in_cm,weight_in_kg):

    height_in_m= height_in_cm/100

    result = weight_in_kg/(height_in_m)**2

    return round(result)

print(bmi(170,69))