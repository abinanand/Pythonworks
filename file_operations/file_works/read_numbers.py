file_path = "file_operations\\file_works\\numbers.txt"
fr = open(file_path,"r")

for line in fr:

    line=line.rstrip("\n")
    
    print(line[::-1])