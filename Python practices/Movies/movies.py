file_path = "Python practices\\Movies\\movies.csv"

fr = open(file_path,"r",encoding="utf-8")

import csv

reader = csv.DictReader(fr)

#1 Read & Display

# Write a Python program to read the file movies.csv and print the first 5 rows.

for i in range(5):

    print(fr.readline().strip())

# 2 Count Lines

# Write a program to count how many movie records are present in movies.csv (excluding the header).

fr.readline()
count = 0
for line in fr:
   count+=1

print("Total movie records = ",count)

# 3 Print Column Names
# Write a program to read the header row and print all column names.
header = fr.readline()
columns = header.strip().split(",")
for col in columns:
    print(col)

# 4 Filter by Year
# Accept a year from the user and display all movie titles released in that year.

year_input = input("Enter year :")
fr.readline()
for line in fr:
    data = line.strip().split(",")
    if data[7]==year_input:
        print(data[0])

# 5 Find Highest Rated Movie

# Read the CSV and print the movie with the highest rating.

header = fr.readline()
highest_rating = 0
best_movie = ""
for line in fr:
    data = line.strip().split(",")
    rating = int(data[5])

    if rating>highest_rating:
        highest_rating=rating
        best_movie=data[0]
print("Highest rated movie :",best_movie)
print("Rating :",highest_rating)

# 6 List Movies by Genre

# Accept a genre from the user (e.g., Action, Drama) and print all matching movies.

genre_input = input("Enter a genre")

fr.readline()
for line in fr:
    data = line.strip().split(",")
    if data[1]==genre_input:
        print(data[0])

#7 Write to a New File

#Create a new CSV file named top_rated.csv and write all movies with rating greater than 8.0.

fw_path = "Python practices\\Movies\\top_rated.csv"

fw = open(fw_path,"w")

header = fr.readline()
fw.write(header)

for line in fr:
    data = line.strip().split(",")
    profitability = float(data[4])

    if profitability>8.0:
        fw.write(line)

# 8 Count Movies by Genre

# Read the file, calculate how many movies are in each genre, and write the output into genre_count.txt

fw_path_genre = "Python practices\\Movies\\genre_count.txt"
fw_genre = open(fw_path_genre,"w")
fr.readline()   

genre_count = {}

for line in fr:
    data = line.strip().split("\t")
    if len(data)<2:
        continue
    genre = data[1]   

    if genre in genre_count:
            genre_count[genre] += 1
    else:
            genre_count[genre] = 1

for genre in genre_count:
    fw_genre.write(genre + " : " + str(genre_count[genre]) + "\n")

fw_genre.close()    
fr.close()


    

