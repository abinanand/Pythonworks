import datetime

def current_day():

    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    today = datetime.datetime.now().weekday()
    print(days[today])

current_day()
