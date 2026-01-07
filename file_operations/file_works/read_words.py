file_path = "file_operations\\file_works\\words.txt"

fr = open(file_path,"r")

for line in fr:

    line = line.replace(" ","")

    print(line,end="")