
def daily_calories(gender,height,weight,age,goal,target,duration,activity=1.2):

    if gender=="male":

        bmr= 10*weight+6.25*height-5*age+5
    else:
        bmr= 10*weight+6.25*height-5*age-161
    total_calorie = bmr*activity
    if goal == "loss":

        target= -(target)
    else:

        target= +(target)
    
    daily_calorie_change = (target*7700)/duration
    daily_goal = total_calorie + daily_calorie_change
    
    return round(daily_goal,2)

print(daily_calories("male",170,69,28,"loss",2,30,1.2))








