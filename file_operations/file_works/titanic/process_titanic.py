file_path = "file_operations\\file_works\\titanic\\dataset.csv"
fr = open(file_path,"r")

import csv

reader = csv.DictReader(fr)

data = [row for row in reader]
print(data)

passenger_name = [dic.get("Name") for dic in data]
print(passenger_name)

total_passenger = [p for p in data]
print("total passenger",len(total_passenger))

genders = [p.get("Sex") for p in data]
male_count = genders.count("male")
female_count = genders.count("female")

print("male_count",male_count)
print("female-count",female_count)

survived_unsurvived = [p.get("Survived") for p in data]
print("survived_count",survived_unsurvived.count("1"))
print("Usurvived_count",survived_unsurvived.count("0"))

all_class = [p.get("Pclass") for p in data]

class_count = {c:all_class.count(c) for c in all_class}
print(class_count)

youngest_oldest = [int(p.get("Age")) for p in data if p.get("Age").isdigit()]
print(youngest_oldest)
print("youngest",min(youngest_oldest))
print("Oldest",max(youngest_oldest))

y_passanger = [p.get("Name") for p in data if p.get("Age").isdigit() and int(p.get("Age"))== min(youngest_oldest)]

print(y_passanger)

first_ten_p = data[:11]

first_ten_name = [p.get("Name") for p in first_ten_p]
print(first_ten_name)

boarding_station = [p.get("Embarked") for p in data if len(p.get("Embarked"))>0]
boarding_station_count = {s:boarding_station.count(s) for s in boarding_station}

print(boarding_station_count)

passenger_below_10 = [p for p in data if p.get("Age").isdigit() and int(p.get("Age"))<10]

print(len(passenger_below_10))

survived_children = [p for p in passenger_below_10 if p.get("Survived")=="1"]
print("Survived children",len(survived_children))

survived_rate = (survived_unsurvived.count("1")/(len(total_passenger)))*100

print("Survival rate",survived_rate)

unsurvived_passenger = [p for p in data if p.get("Survived")=="0"]
unsurvived_count = len(unsurvived_passenger)
unsurvived_rate = (unsurvived_count/len(data))*100
print("Unsurvived rate",unsurvived_rate)

male_passenger = [p for p in data if p.get("Sex")=="male"]
male_survived = [p for p in male_passenger if p.get("Survived")=="1"]

male_survived_rate = len(male_survived)/len(male_passenger)*100

print("Male survived rate",male_survived_rate)

female_passenger = [p for p in data if p.get("Sex")=="female"]
female_survived = [p for p in female_passenger if p.get("Survived")=="1"]

female_survived_rate = len(female_survived)/len(female_passenger)*100
print("Female survived rate",female_survived_rate)

total_class = [p.get("Pclass") for p in data]

class_c = {c:total_class.count(c) for c in total_class}

survived = [p.get("Pclass") for p in data if p.get("Survived")=="1"]

survived_class_count = {c:survived.count(c) for c in survived}
print(survived_class_count)


for k,v in class_c.items():

    s_p = survived_class_count.get(k)

    rate = (s_p/v)*100

    

