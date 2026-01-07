import csv

file_path = "Python practices\\Nutrition\\Food_Nutrition_Dataset.csv"
fr = open(file_path,"r",encoding="utf-8")
reader = csv.DictReader(fr)
data = [row for row in reader]

#1.	Find number of rows and columns in the dataset.

num_rows = len(data)-1
num_colums = len(data[0])

print("Number of rows =",num_rows)
print("Number of columns =",num_colums)

#2.	Display the first 5 food items.

for i in range(5):

    print(data[i]["food_name"])

#3.	List all unique categories in the dataset.

unique_categories = set()   

for row in data:
    unique_categories.add(row["category"])   

for category in unique_categories:
    print(category)

unique_list = list(unique_categories)
print(unique_list)

#4.	Find the total calories of all foods combined.
total_calories = 0

for row in data:
    total_calories += float(row["calories"])

print("Total Calories = ",total_calories)




