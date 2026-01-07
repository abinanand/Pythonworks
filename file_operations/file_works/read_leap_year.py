file_path = "C:\\Users\\ABIN ANAND\\Desktop\\Development Journey\\Python Works\\file_operations\\file_works\\year.txt"
list_leap = []
fr = open(file_path,"r")

for line in fr:

    year = int(line.rstrip("\n"))

    if year%100==0 and year%400==0 or year%100!=0 and year%4==0:

        list_leap.append(year)

print(list_leap)

    