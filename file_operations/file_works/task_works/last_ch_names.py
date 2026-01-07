file_path = "file_operations\\file_works\\task_works\\names.txt"

first_last_char_path = "file_operations\\file_works\\task_works\\first_last_ch.txt"

fr = open(file_path,"r")

fw_first_last = open(first_last_char_path,"w")

for line in fr:

    word = line.rstrip("\n")

    fw_first_last.write(word[0]+" " + word[-1]+"\n")
print("program end")
