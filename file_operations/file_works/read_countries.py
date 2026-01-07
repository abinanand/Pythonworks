file_path = "C:\\Users\\ABIN ANAND\\Desktop\\Development Journey\\Python Works\\file_operations\\file_works\\countries.txt"

fr = open(file_path,"r")

for line in fr:
    print(line,end="")