file_path = "file_operations\\file_works\\colours.txt"

fr = open(file_path,"r")

for line in fr:
    print(line,end="")