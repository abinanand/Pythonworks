
"""
Male = 10*weight(kg)+6.25*height(cm)-5*age+5
Female = 10*weight(kg)+6.25*height(cm)-5*age-161
"""


def daily_calories(gender,height,weight,age,activity=1.2):

    if gender=="male":

        bmr= 10*weight+6.25*height-5*age+5

    else:

        bmr= 10*weight+6.25*height-5*age-161

    return bmr*activity

print(daily_calories("male",170,69,28))