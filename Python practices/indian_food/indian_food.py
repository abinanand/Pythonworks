file_path = "Python practices\\indian_food\\country_wise_latest_covid.csv"
fr = open(file_path,"r",encoding="utf-8")

import csv

reader = csv.DictReader(fr)

data = list(reader)

#1. How many countries are in the dataset?
print (len(data))

#2. Print the first 5 country names

for row in data[:5]:
    print(row["Country/Region"])

#3. Find total confirmed cases globally

total_confirmed = sum(int(row["Confirmed"])for row in data)
print ("Total confirmed = ",total_confirmed)

#4. Find total deaths globally

total_death = sum(int(row["Deaths"]) for row in data)
print ("Total death globally = ",total_death)

#5. Country with highest confirmed cases

highest_country =max(data, key=lambda x: int(x["Confirmed"]))
print (highest_country["Country/Region"],highest_country["Confirmed"])

#6. Country with highest deaths
highest_country_death = max(data, key = lambda x: int(x["Deaths"]))
print(highest_country_death["Country/Region"],highest_country_death["Deaths"])

#7. Top 5 countries by confirmed cases
top_5 = sorted(data, key = lambda x: int(x["Confirmed"]), reverse=True)[:5]
for c in top_5:
    print(c["Country/Region"], c['Confirmed'])

#8. Countries with zero deaths
zero_death = [row["Country/Region"]for row in data if int(row["Deaths"])==0]
print (zero_death)

#9. Countries with more recovered than active cases

result = [row["Country/Region"] for row in data if int(row["Recovered"])>int(row["Active"])]
print (result)

#10. Total confirmed cases by WHO Region

region_confirmed = {}

for row in data:
    region = row['WHO Region']
    confirmed = int(row['Confirmed'])
    region_confirmed[region] = region_confirmed.get(region, 0) + confirmed

print(region_confirmed)