file_path = "file_operations\\file_works\\task_works\\numbers.txt"

last_digit_path = "file_operations\\file_works\\task_works\\last_digit.txt"

fr = open(file_path,"r")

fw_last_digit = open(last_digit_path,"w")

for line in fr:

    num = int(line.strip())
    last_digit = num%10

    fw_last_digit.write(str(last_digit)+"\n")

print("Program end")