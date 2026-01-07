file_path = "file_operations\\file_works\\task_works\\numbers.txt"

even_path = "file_operations\\file_works\\task_works\\even_numbers.txt"
odd_path = "file_operations\\file_works\\task_works\\odd_numbers.txt"

fr = open(file_path,"r")
fw_even = open(even_path,"w")
fw_odd = open(odd_path,"w")

for line in fr:

    num = int(line.rstrip("\n"))

    if num%2==0:
        fw_even.write(str(num)+"\n")

    else:
        fw_odd.write(str(num)+"\n")

print("Program end")

