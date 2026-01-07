years = [2005, 2004, 2008, 2010, 2024, 2028, 2024, 2005]

def is_leap(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

recursive_leap_years = []

for y in years:
    if is_leap(y) and years.count(y) > 1 and y not in recursive_leap_years:
            recursive_leap_years.append(y)

print(recursive_leap_years)