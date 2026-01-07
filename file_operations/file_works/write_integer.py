file_path = "file_operations\\file_works\\integer.txt"

fw = open(file_path,"w")

for num in range(100,1001):

    fw.write(str(num)+"\n")