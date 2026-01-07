file_path = "file_operations\\file_works\\task_works\\numbers.txt"
perfect_path = "file_operations\\file_works\\task_works\\perfect_numbers.txt"

fr = open(file_path,"r")
fw_perfect = open(perfect_path,"w")


for line in fr:

    num = int(line.rstrip("\n"))
    total =0
    for i in range(1,num):
        if num%i==0:
            total+=i

    if total == num:
        fw_perfect.write(str(num)+"\n")

print("Program end")
