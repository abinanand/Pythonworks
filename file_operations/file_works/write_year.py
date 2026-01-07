file_path = "file_operations\\file_works\\year.txt"

fw = open(file_path,"w")

for year in range(1800,2026):

    fw.write(str(year)+"\n")