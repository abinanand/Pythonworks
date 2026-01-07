file_path = "Python practices\\students\\python_basics_report.csv"
fr = open(file_path,"r",encoding="utf-8")

import csv
reader = csv.DictReader(fr)
# Write a Python program to read the file students_data.csv and print every row.
#for row in reader:
#    print(row)

# Count Total Students, Count how many students are in the dataset.
#count =0
#for row in reader:
#    count+=1

#print("Total count = ",count)

#Show Only Names, Print only the Name column for all students.
#for row in reader:
#    print(row["NAME"])

# Students in Python Batch, Print all students whose BATCH = "Python".

#for row in reader:
#    if row["BATCH "]=="Python":
#        print(row["NAME"])

# Students With 100% Attendance, Print names of students whose PRESENT_% = 100.

#for row in reader:
#    if row["PRESENT_%"] == "100":
#        print(row["NAME"])

# Show MCQ1 Marks, Print only names and MCQ1 values.
#for row in reader:
#    print(row["NAME"],"-",row["MCQ1"])

#Convert CSV to List, Read the CSV and convert it into a list of dictionaries and print it.
#students=[]
#for row in reader:
#    students.append(row)

#print(students)

# Find Student With Highest OVERALL, Print the name and OVERALL% of the top performer.
#top_name=""
#top_score = 0
#for row in reader:
#    if row["OVERALL"]!="-" and row["OVERALL"] !=" ":
#        score = float(row["OVERALL"])
#        if score > top_score:
#            top_score=score
#            top_name=row["NAME"]
#print(top_name,"-",top_score)

#Filter LOW Performers (<30% Overall), Print students whose OVERALL < 30%.
#for row in reader:
#    if row["OVERALL"] not in ("-"," "):
#        if float(row["OVERALL"]<"30"):
#            print(row["NAME"],"-",row["OVERALL"])

# Find Students With Missing Values(-), Print names of students who contain “-” in any column.
#for row in reader:
#    if "-" in row.values():
#        print(row["NAME"])

#Append a New Student, Add a new row to the existing CSV.
#fa = open(file_path,"a")
#fa.write("New Student 60,50,55,18,17,12,54.5,6,28,90,3,10,Python")

# Count Python vs Data Science Batch, Print:Total Python students and Total Data Science students
#count_data = 0
#count_python = 0
#for row in reader:
#    if row["BATCH "] =="Python":
#        count_python+=1
#    elif row["BATCH "] =="Data Science":
#        count_data+=1

#print("count_data-science = ",count_data)
#print("count_python = ",count_python)

# List Students With ABSENT_% > 20, Print full details of students whose ABSENT_% > 20.
#for row in reader:
#    if row["ABSENT_%"] not in ("-"," "):
#        try:
#            if float(row["ABSENT_%"])>20:
#                print(row)
#        except ValueError:
#            pass


